# Run inside the extracted v0.4 folder after: pip install rdflib pyshacl
from rdflib import Graph
from pyshacl import validate
g=Graph().parse('indonesia_solar_domain_ontology_v04.ttl')
s=Graph().parse('ontology_shapes_v04.ttl')
conforms, report, text=validate(g, shacl_graph=s, inference='none')
print(text)
assert conforms, 'SHACL violations detected'
