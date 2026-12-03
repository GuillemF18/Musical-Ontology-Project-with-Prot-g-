#!/usr/bin/env python3
"""
Competency Question SPARQL Validation Suite
===========================================
Executes SPARQL queries over music_ontology.owl to verify that the ontology
satisfies and answers competency questions across all four categories:
  - Category A: Taxonomy & Hierarchy
  - Category B: Properties & Values
  - Category C: Pragmatics & Domain Reasoning
  - Category D: Specific Knowledge Base Analytics
"""

from rdflib import Graph

def run_tests():
    print("[+] Loading music_ontology.owl...")
    g = Graph()
    g.parse("music_ontology.owl", format="xml")
    print(f"[+] Loaded {len(g)} triples successfully.\n")

    queries = [
        # =====================================================================
        # OFFICIAL COMPETENCY QUESTIONS (SLIDE 2 & SLIDE 22-26 RECAP SESSION)
        # Formalism: SPARQL (Joins, Aggregations, Grouping, and Ordering)
        # =====================================================================
        (
            "OFFICIAL CQ 3 (SPARQL): Multi-album artist aggregation of releases, track counts, and average track duration",
            """
            PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
            PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
            SELECT ?artistName (COUNT(DISTINCT ?album) AS ?albumCount) (COUNT(?track) AS ?totalTracks) (ROUND(AVG(?duration)) AS ?avgDurationSec)
            WHERE {
                ?album a mo:Album ;
                       mo:performedBy ?artist ;
                       mo:hasTrack ?track .
                ?artist rdfs:label ?artistName .
                ?track mo:durationSeconds ?duration .
            }
            GROUP BY ?artistName
            ORDER BY DESC(?totalTracks)
            """
        ),
        (
            "OFFICIAL CQ 4 (SPARQL): Which musical tracks were composed by an artist who is an official band member signed to EMI Records, and what is their parent album and tempo in BPM?",
            """
            PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
            PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
            SELECT ?trackTitle ?composerName ?bandName ?albumTitle ?tempo
            WHERE {
                ?band mo:signedBy mo:EMIRecords ;
                      rdfs:label ?bandName .
                ?composer mo:isMemberOf ?band ;
                          rdfs:label ?composerName .
                ?track mo:composedBy ?composer ;
                       rdfs:label ?trackTitle ;
                       mo:isPartOf ?album ;
                       mo:tempoBPM ?tempo .
                ?album rdfs:label ?albumTitle .
            }
            ORDER BY ?tempo
            """
        ),

        # =====================================================================
        # EXTENDED VERIFICATION CATALOG
        # =====================================================================
        # CATEGORY A: Taxonomy
        (
            "CQ 1.1: What are the direct subclasses of MusicalWork?",
            """
            PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
            PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
            SELECT ?subClass WHERE {
                ?subClass rdfs:subClassOf mo:MusicalWork .
                FILTER(!isBLANK(?subClass))
            }
            """
        ),
        (
            "CQ 1.2: What are the distinguished release types under Release?",
            """
            PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
            PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
            SELECT ?releaseType WHERE {
                ?releaseType rdfs:subClassOf mo:Release .
                FILTER(!isBLANK(?releaseType))
            }
            """
        ),
        (
            "CQ 1.3: What types of music events are modeled in the taxonomy?",
            """
            PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
            PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
            SELECT ?eventType WHERE {
                ?eventType rdfs:subClassOf mo:MusicEvent .
                FILTER(!isBLANK(?eventType))
            }
            """
        ),
        (
            "CQ 1.4: Are SoloArtist and Organization declared disjoint?",
            """
            PREFIX owl: <http://www.w3.org/2002/07/owl#>
            PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
            ASK {
                mo:SoloArtist owl:disjointWith mo:Organization .
            }
            """
        ),

        # CATEGORY B: Properties & Values
        (
            "CQ 2.1: Which individual members belong to the band Queen?",
            """
            PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
            PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
            SELECT ?member ?memberName WHERE {
                ?member mo:isMemberOf mo:Queen ;
                        rdfs:label ?memberName .
            }
            """
        ),
        (
            "CQ 2.2: What is the legal birth name and birth date of Freddie Mercury?",
            """
            PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
            SELECT ?realName ?birthDate WHERE {
                mo:FreddieMercury mo:realName ?realName ;
                                  mo:birthDate ?birthDate .
            }
            """
        ),
        (
            "CQ 2.3: What is the duration in seconds, tempo BPM, and ISRC code of 'Bohemian Rhapsody'?",
            """
            PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
            SELECT ?duration ?tempo ?isrc WHERE {
                mo:BohemianRhapsody mo:durationSeconds ?duration ;
                                    mo:tempoBPM ?tempo ;
                                    mo:isrcCode ?isrc .
            }
            """
        ),
        (
            "CQ 2.4: Which record label signed Coldplay, and which album did they release in 2002?",
            """
            PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
            PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
            SELECT ?label ?albumTitle ?releaseDate WHERE {
                mo:Coldplay mo:signedBy ?lbl .
                ?lbl rdfs:label ?label .
                ?album mo:performedBy mo:Coldplay ;
                       a mo:Album ;
                       rdfs:label ?albumTitle ;
                       mo:releaseDate ?releaseDate .
                FILTER(STRSTARTS(STR(?releaseDate), "2002"))
            }
            """
        ),

        # CATEGORY C: Pragmatics & Reasoning
        (
            "CQ 3.1: Which tracks sample an earlier musical work, and what is the sampled track title?",
            """
            PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
            PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
            SELECT ?trackTitle ?sampledTitle WHERE {
                ?track mo:samples ?sampledTrack ;
                       rdfs:label ?trackTitle .
                ?sampledTrack rdfs:label ?sampledTitle .
            }
            """
        ),
        (
            "CQ 3.2: Which live concert performances were held in venues located in Barcelona, Spain?",
            """
            PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
            PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
            SELECT ?eventTitle ?venueName ?city WHERE {
                ?event a mo:LivePerformance ;
                       rdfs:label ?eventTitle ;
                       mo:heldAt ?venue .
                ?venue rdfs:label ?venueName ;
                       mo:locatedIn mo:Barcelona .
                mo:Barcelona rdfs:label ?city .
            }
            """
        ),
        (
            "CQ 3.3: Which tracks contain explicit lyrics advisory content?",
            """
            PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
            PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
            SELECT ?trackTitle ?artistName WHERE {
                ?track a mo:Track ;
                       mo:isExplicit true ;
                       rdfs:label ?trackTitle ;
                       mo:performedBy ?artist .
                ?artist rdfs:label ?artistName .
            }
            """
        ),
        (
            "CQ 3.4: Which mutual collaborations are recorded between artists?",
            """
            PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
            PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
            SELECT ?artist1Name ?artist2Name WHERE {
                ?artist1 mo:collaboratesWith ?artist2 ;
                         rdfs:label ?artist1Name .
                ?artist2 rdfs:label ?artist2Name .
            }
            """
        ),

        # CATEGORY D: Dataset Analytics
        (
            "CQ 4.1: How many total audio tracks are packaged across each release?",
            """
            PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
            PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
            SELECT ?releaseTitle (COUNT(?track) AS ?numTracks) WHERE {
                ?track mo:isPartOf ?release .
                ?release rdfs:label ?releaseTitle .
            }
            GROUP BY ?releaseTitle
            ORDER BY DESC(?numTracks)
            LIMIT 5
            """
        ),
        (
            "CQ 4.2: Which venues have a maximum capacity exceeding 50,000 spectators?",
            """
            PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
            PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
            SELECT ?venueName ?capacity WHERE {
                ?venue a mo:Venue ;
                       rdfs:label ?venueName ;
                       mo:maximumCapacity ?capacity .
                FILTER(?capacity >= 50000)
            }
            ORDER BY DESC(?capacity)
            """
        ),
        (
            "CQ 4.3: Which artists have received Grammy Awards?",
            """
            PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
            PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
            SELECT DISTINCT ?artistName ?awardName WHERE {
                ?artist mo:awardedWith ?award ;
                        rdfs:label ?artistName .
                ?award rdfs:label ?awardName .
                FILTER(CONTAINS(STR(?awardName), "Grammy"))
            }
            """
        )
    ]

    for title, q in queries:
        print(f"=== {title} ===")
        res = g.query(q)
        if res.type == "ASK":
            print(f"  Result: {res.askAnswer}")
        else:
            for row in res:
                print("  " + " | ".join(str(val) for val in row))
        print()

if __name__ == "__main__":
    run_tests()
