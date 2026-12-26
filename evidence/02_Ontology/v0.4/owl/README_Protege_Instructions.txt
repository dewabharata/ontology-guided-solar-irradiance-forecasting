ONTOLOGY SCHEMA DIAGRAM FOR PROTÉGÉ — solar irradiation forecasting
Source: Notebook 08d static RDF ontology `ontology_refined_graph_08d.ttl`
Source SHA-256: deb8c752c39b1da07ea303caf261ee5cb22df5b5113b2ad3521f752d999dd19d

FILES
1. Solar_Core_Ontology_Protege.owl — RECOMMENDED FOR CLASS DIAGRAM. RDF/XML
   derived presentation view containing 15 original classes, 16 original object properties,
   and 21 original data properties. The original IRIs and explicit subclass axioms are kept.
   Nine unambiguous class domain/range links were added TO THIS VISUALIZATION VIEW ONLY;
   each is independently checked against all existing source assertions and flagged in
   Ontology_Classes_Properties_Mapping.csv. They are not original ontology axioms and
   are not source ontology logical constraints.
2. Solar_Core_Ontology_with_Examples_Protege.owl — same diagram ontology PLUS selected
   real individuals from 08d to visualize RDF links. Includes only existing assertions.
3. Canonical_08d_Ontology_Source.ttl — ORIGINAL full ontology (byte-for-byte from ZIP)
   for reproduction/tracing. It has OWL 2 DL profile issues identified by Notebook 08e;
   use the core view for visual diagram and the separate derived normalized 08e view
   for logical-consistency claims. Do not assert the raw canonical TTL is OWL2DL consistent.
4. Ontology_Classes_Properties_Mapping.csv — original vs presentation-view relations.
5. generation_audit.json — integrity counts.

CORE CLASSES IN THE PRESENTATION VIEW
* Geographic: Location, ERA5GridPoint, GeographicRegion, LatitudeBand
* Climatic: TrainingPeriodClimatology, MonthlyTrainingClimatology,
  RainfallSeasonalityProfile, ClimateZone, RainfallPattern
* Observations: MeteorologicalVariable, SolarRadiationVariable, DailyObservationRecord
* Operational graph: GraphEdgeAssertion

KEY TRUE OBJECT PROPERTIES AND THEIR STATUS
- Location --hasGridPoint--> ERA5GridPoint [originally declared + asserted]
- Location --belongsToRegion--> GeographicRegion [originally declared + asserted]
- Location --hasTrainingClimatology--> TrainingPeriodClimatology [observed in 08d;
  DOMAIN/RANGE are convenience additions in diagram file]
- TrainingPeriodClimatology --hasMonthlyClimatology--> MonthlyTrainingClimatology
  [observed, derived diagram domain/range]
- GraphEdgeAssertion --sourceLocation/targetLocation--> Location
  [440 actual 08d static edge assertions, derived diagram domain/range]
- Location --hasClimateZone--> ClimateZone [declared class/property; 0 assertions]
- Köppen was encoded in 08d by the datatype property koppenGeigerClass on Location
  (24 literal assertions: Af, Am, Aw, Cfb), as well as relationType='koppen'
  on 08d GraphEdgeAssertion. Do NOT draw an empirically populated
  Location--hasClimateZone-->ClimateZone relation.
- `relationType`, `edgeWeight`, `graphProtocol` are properties of GraphEdgeAssertion.
- The monthly time-causal adjacency tensors and date mapping remain EXTERNAL
  Notebook 08d/08e artifacts, not new RDF GraphSnapshot individuals in this OWL file.

HOW TO CAPTURE THE DIAGRAM IN PROTÉGÉ
1. File > Open > Solar_Core_Ontology_Protege.owl.
2. Under the Entities/Classes tab check class and property IRIs. In Protégé OntoGraf
   (Window > Tabs > OntoGraf, if installed), center on Location and expand relevant
   linked classes and object properties; enable property relation display. Exact menu
   names depend on the Protégé/plugin version.
3. OWLViz primarily shows subclass hierarchy, and will NOT by itself draw the
   `hasGridPoint`, `hasTrainingClimatology`, or `sourceLocation` relations. OntoGraf
   or an entity-relation renderer is preferable.
4. Choose `rdfs:label` or Short form in Entity Renderer. Keep ~10-13 classes and
   relation links to avoid an unreadable figure. Export SVG/PNG at high resolution
   using available Protégé plugin export, or take a high-resolution screenshot.
5. Use the with_Examples version when you want to inspect actual Location or
   GraphEdgeAssertion links, not when capturing a compact CLASS ontology diagram.

PRESENTATION VIEW DESCRIPTION
Fig. 1. Core ontology schema for daily solar irradiation forecasting,
shown as a publication-oriented Protégé view of the research ontology.
Dashed or annotated conceptual links, if manually added to a figure, must be
clearly distinguished from populated object-property assertions.

Scope: This is a selective diagram, not the 25 temporal adjacency
snapshots nor an exhaustive representation of all ontology instances.
