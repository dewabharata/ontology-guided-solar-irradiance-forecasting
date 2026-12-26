#!/usr/bin/env python3
"""Verify a v1.1 reproduction release without training or inference.
Optional NumPy enables exact graph-array and RDF reconstruction checks.
Supply the separate Zenodo archive for external input verification and restoration.
"""
import argparse, collections, csv, hashlib, io, json, math, re, sys, zipfile
from pathlib import Path, PurePosixPath
def sha(b): return hashlib.sha256(b).hexdigest()
def require(ok,desc):
    if not ok: raise ValueError(desc)
def csvbytes(b): return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'))))
def safe_path(name):
    p=PurePosixPath(name)
    require(not p.is_absolute() and '..' not in p.parts and '\\' not in name, 'Unsafe path: '+name)
def verify(args):
    with zipfile.ZipFile(args.package) as z:
        names=z.namelist(); require(len(names)==len(set(names)), 'Duplicate archive members')
        for name in names:safe_path(name)
        def rr(name):return csvbytes(z.read('reproduction/'+name))
        m=json.loads(z.read('reproduction/PACKAGE_METADATA.json'))
        require(m['release_version']=='1.1','Unexpected package version')
        inv=csvbytes(z.read('REPRODUCTION_FILE_INVENTORY.csv'))
        nset={r['relative_path'] for r in inv}
        require(len(inv)==len(nset) and set(names)==nset|{'REPRODUCTION_FILE_INVENTORY.csv'},'Release inventory membership mismatch')
        h={}
        for r in inv:
            b=z.read(r['relative_path']); digest=sha(b)
            require(digest==r['sha256'] and len(b)==int(r['bytes']),'Release member mismatch: '+r['relative_path'])
            h[r['relative_path']]=digest
        print('PASS: complete release inventory:',len(inv),'files')
        for line in z.read('reproduction/MANIFEST_SHA256.txt').decode().splitlines():
            d,n=line.split('  ',1);require(h['reproduction/'+n]==d,'Manifest file mismatch: '+n)
        index=rr('ARTIFACT_INDEX.csv'); ah={r['relative_path']:r['sha256'] for r in index}
        incl=[r for r in index if r['availability']=='IN_RELEASE']
        ext=rr('EXTERNAL_DATA_MAP.csv')
        require(len(ext)==55 and len({r['restore_path'] for r in ext})==55,'External dataset map coverage')
        for r in incl:require(h.get(r['relative_path'])==r['sha256'],'Indexed artifact mismatch: '+r['relative_path'])
        for r in ext:
            require(r['restore_path'] not in names and ah[r['restore_path']]==r['sha256'],'External input mismatch: '+r['restore_path'])
        print('PASS: artifact index and external dataset references')
        for r in rr('PREPROCESSING_AND_LOCK_MANIFEST.csv'):
            require(ah[r['relative_path']]==r['sha256'] and (not r['expected_recorded_sha256'] or r['expected_recorded_sha256']==r['sha256']),'Preprocessing/lock reference mismatch: '+r['relative_path'])
        lockpath=m['lock_path'];require(h[lockpath]==m['lock_sha256'],'Original lock digest differs')
        lock=json.loads(z.read(lockpath));pop={(str(r['source']),r['tag']):r['sha256'] for r in lock['plan']['checkpoint_population']}
        require(len(pop)==140,'Unexpected frozen neural cohort')
        runs=rr('EXPERIMENT_REPRODUCTION_MANIFEST.csv');require(len(runs)==222 and len({r['run_id'] for r in runs})==222,'Unexpected run manifest population')
        nn=0;nh=0;cs=set();holdout_rows=0
        bymetric=collections.Counter()
        for r in runs:
            tag=r['run_id'].split('/')[-1];rid=r['run_id'];f=json.loads(z.read(r['validation_freeze_path']))
            for col,dig in [('checkpoint_path','checkpoint_sha256'),('validation_prediction_path','validation_prediction_sha256'),('run_manifest_path','run_manifest_sha256'),('training_history_path','training_history_sha256'),('protocol_path','protocol_sha256'),('validation_freeze_path','validation_freeze_sha256'),('scaler_path','scaler_sha256'),('graph_file_path','graph_file_sha256'),('notebook_path','notebook_sha256'),('holdout_record_path','holdout_record_sha256'),('holdout_prediction_path','holdout_prediction_sha256'),('holdout_freeze_path','holdout_freeze_sha256'),('learned_graph_edge_export_path','learned_graph_edge_export_sha256')]:
                if r.get(col):require(h.get(r[col])==r[dig],f'Run reference mismatch: {rid}, {col}')
            if r['backbone']!='Statistical':
                nn+=1;cp=r['checkpoint_path'];cs.add(cp)
                require(len(z.read(cp))==int(r['checkpoint_bytes']) and f['checkpoints'][tag]==r['checkpoint_sha256'] and f['validation_predictions'][tag]==r['validation_prediction_sha256'],'Frozen checkpoint/prediction mismatch: '+rid)
            else:require(f['simple_baseline_predictions'][r['variant']]==r['validation_prediction_sha256'],'Baseline freeze mismatch')
            if r['included_in_2025_lock']=='True':
                nh+=1;rec=json.loads(z.read(r['holdout_record_path']));fr=json.loads(z.read(r['holdout_freeze_path']))
                require(r['lock_sha256']==h[lockpath]==rec['lock_sha256']==fr['lock_sha256'],'Locked record digest mismatch')
                require(rec['pred_sha256']==fr['predictions'][tag]==r['holdout_prediction_sha256'] and fr['records'][tag]==r['holdout_record_sha256'],'Locked prediction reference mismatch')
                if r['backbone']!='Statistical':require(pop[(r['source_notebook'],tag)]==r['checkpoint_sha256']==rec['checkpoint_sha256'],'Locked checkpoint mismatch')
                else:require(r['variant'] in ['P0','P1'],'Unknown deterministic baseline')
                pred=csvbytes(z.read(r['holdout_prediction_path']));holdout_rows+=len(pred)
                keys={(x['date'],x['location_id']) for x in pred};require(len(pred)==8760==len(keys) and len({x['date'] for x in pred})==365 and len({x['location_id'] for x in pred})==24 and all(x['snapshot_index']=='24' for x in pred),'Holdout site/date/graph coverage mismatch')
                e=[float(x['predicted'])-float(x['actual']) for x in pred]
                mae=math.fsum(map(abs,e))/len(e);rmse=math.sqrt(math.fsum(x*x for x in e)/len(e))
                require(abs(mae-float(r['holdout_MAE']))<1e-8 and abs(rmse-float(r['holdout_RMSE']))<1e-8,'Archived holdout metrics mismatch: '+rid)
            else:require(not r['holdout_prediction_path'] and (r['source_notebook'],tag) not in pop,'Validation-only run unexpectedly in holdout')
        require(nn==220 and nh==142 and len(cs)==220 and set(n for n in names if n.endswith('.pt'))==cs and holdout_rows==1243920,'Checkpoint/prediction population mismatch')
        print('PASS: 220 checkpoint binaries, 222 validation runs, 142 locked runs (140 neural + 2 deterministic)')
        print('PASS: independently replayed recorded MAE/RMSE for',holdout_rows,'holdout prediction rows; no inference')
        for r in rr('REPORT_EVIDENCE_MAP.csv'):require(ah[r['source_path']]==r['source_sha256'],'Report evidence reference mismatch')
        for r in rr('HISTORICAL_PREDICTION_INDEX.csv'):require(h[r['prediction_path']]==r['prediction_sha256'],'Historical prediction digest mismatch')
        for r in rr('LOCKED_CODE_PROVENANCE.csv'):
            j=json.loads(z.read(r['notebook_path']))
            if r['selector'].startswith('cell '):digest=sha(''.join(j['cells'][int(r['selector'].split()[-1])]['source']).encode())
            else:digest=sha(json.dumps([re.sub(r"(?m)^PREVIOUS_EXPOSURE=.*$","PREVIOUS_EXPOSURE='<declared separately>'",''.join(c['source'])) for c in j['cells'] if c['cell_type']=='code'],sort_keys=True,indent=2,allow_nan=False).encode())
            require(digest==r['recorded_sha256']==r['recomputed_sha256'],'Locked code changed')
        print('PASS: manuscript evidence map, historical predictions, locked code digests')
        try:import numpy as np
        except ImportError:print('NOT VERIFIED: exact array/RDF reconstruction (install numpy to enable)')
        else:
            snaps=rr('GRAPH_SNAPSHOT_MANIFEST.csv');p=snaps[0]['canonical_npz_path']
            assert len(snaps)==25
            q=np.load(io.BytesIO(z.read(p)),allow_pickle=False);A=q['typed_adjacency'];loc=list(q['location_id']);relations=list(q['relation_type'])
            rdf=np.zeros_like(A);tab=np.zeros_like(A);nedge=0
            for r in snaps:
                i=int(r['snapshot_index']);blob=z.read(r['rdf_path'])
                require(sha(A[i].tobytes())==r['tensor_sha256'] and sha(blob)==r['rdf_sha256'],'Snapshot byte digest mismatch')
                triples=collections.defaultdict(dict)
                for line in blob.decode().splitlines():
                    match=re.match(r'^<([^>]+)> <([^>]+)> (.*) \.$',line)
                    if not match:continue
                    sub,pred,obj=match.groups();key=pred.split('#')[-1]
                    if not re.search(r'#snapshot_\d+_relation_\d+_edge_\d+_\d+$',sub) or key not in {'sourceLocation','targetLocation','edgeTypeId','relationType','edgeWeight','evidenceSource','graphSnapshot','type'}:continue
                    if obj.startswith('<'):v=obj[1:-1].split('#')[-1]
                    else:
                        lit=re.match(r'^"((?:\\.|[^"\\])*)"(?:\^\^<[^>]+>)?$',obj);require(lit is not None,'Invalid edge literal');v=lit.group(1)
                    require(key not in triples[sub],'Duplicate RDF edge property');triples[sub][key]=v
                for edge in triples.values():
                    k=int(edge['edgeTypeId']);ix=(i,k,loc.index(edge['sourceLocation']),loc.index(edge['targetLocation']))
                    require(edge['type']=='TimeCausalGraphEdgeAssertion' and edge['relationType']==relations[k] and edge['graphSnapshot']==f'temporal_snapshot_{i:02d}' and rdf[ix]==0 and edge.get('evidenceSource'),'Invalid RDF edge/provenance')
                    rdf[ix]=np.float32(edge['edgeWeight']);nedge+=1
            ep=next(n for n in names if n.endswith('/gnn_directed_edges_08d.csv'));seen=set()
            for edge in csvbytes(z.read(ep)):
                ix=(int(edge['snapshot_index']),int(edge['edge_type_id']),loc.index(edge['source_location']),loc.index(edge['target_location']))
                require(ix not in seen and relations[ix[1]]==edge['edge_type'],'Invalid tabular edge');seen.add(ix);tab[ix]=np.float32(edge['edge_weight'])
            require(nedge==12676==len(seen) and np.array_equal(rdf,A) and np.array_equal(tab,A),'RDF/tabular graph reconstruction differs')
            banks={}
            for r in rr('GRAPH_CONFIGURATION_MANIFEST.csv'):
                if not r['tensor_sha256']:continue
                p=r['container_path'];key=r['array_selector']
                if r['variant']=='B2':a=np.zeros_like(A)
                elif r['variant']=='B3':a=np.zeros_like(A);a[:,0]=A[:,0]
                else:
                    if p not in banks:banks[p]=np.load(io.BytesIO(z.read(p)),allow_pickle=False)
                    a=banks[p][key]
                require(sha(a.tobytes())==r['tensor_sha256'],'Graph configuration digest mismatch: '+r['graph_id'])
            print('PASS: 25 snapshot digests, graph configuration arrays, and 12,676 RDF/tabular directed edge assertions reconstructed bit-exactly')
        counts=rr('SITE_DATE_RECONCILIATION.csv');require([(r['raw_site_date_mappings'],r['lookback_only'],r['eligible_forecast_samples']) for r in counts]==[('17520','720','16800'),('4368','0','4368'),('21888','720','21168')],'Sample count reconciliation mismatch')
        print('PASS: site-date count reconciliation')
        if args.dataset:
            require(sha(args.dataset.read_bytes())==m['dataset_archive_sha256'],'Zenodo dataset ZIP hash mismatch')
            with zipfile.ZipFile(args.dataset) as dz:
                payload={}
                for r in ext:
                    b=dz.read(r['zenodo_member']);require(sha(b)==r['sha256'] and len(b)==int(r['bytes']),'Zenodo input mismatch: '+r['zenodo_member'])
                    payload[r['restore_path']]=b
                print('PASS:',len(payload),'external input files matched to exact Zenodo archive')
                if args.restore_to:
                    root=args.restore_to
                    require((root/'03_Notebooks').is_dir() and (root/'04_Experiments').is_dir(),'Extract the reproduction package to restore-to directory first')
                    for name,b in payload.items():
                        safe_path(name);p=root/name
                        require(not p.exists() or sha(p.read_bytes())==sha(b),'Refusing to overwrite differing input: '+name)
                    for name,b in payload.items():
                        p=root/name;p.parent.mkdir(parents=True,exist_ok=True)
                        if not p.exists():p.write_bytes(b)
                    print('RESTORED:',len(payload),'exact input files; existing scientific files unchanged')
        else:
            require(not args.restore_to,'--restore-to requires --dataset')
            print('NOT VERIFIED: external dataset files (pass --dataset for exact verification)')
    print('Reproduction release verification complete. No training, inference, bootstrap resampling or SHACL/OWL reasoner execution performed.')
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('package',type=Path);ap.add_argument('--dataset',type=Path);ap.add_argument('--restore-to',type=Path)
    try:verify(ap.parse_args())
    except (ValueError,KeyError,OSError,zipfile.BadZipFile) as e:print('FAIL:',str(e),file=sys.stderr);sys.exit(1)
