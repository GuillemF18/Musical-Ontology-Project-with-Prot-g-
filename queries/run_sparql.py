#!/usr/bin/env python3
"""
SPARQL Competency Questions Runner (CQ3 & CQ4)
==============================================
Executes cq3.sparql and cq4.sparql over ../ontology/music_ontology.owl
using rdflib and prints formatted results.
"""

import os
from rdflib import Graph


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    owl_path = os.path.abspath(os.path.join(here, "..", "ontology", "music_ontology.owl"))

    g = Graph()
    g.parse(owl_path, format="xml")
    print(f"[+] Loaded {owl_path} ({len(g)} triples).")

    for fname, title in [
        ("cq3.sparql", "CQ3: Multi-Album Artist Track & Duration Aggregation"),
        ("cq4.sparql", "CQ4: Tracks Composed by Band Members Signed to EMI Records"),
    ]:
        q_path = os.path.join(here, fname)
        with open(q_path, "r", encoding="utf-8") as f:
            query_str = f.read()

        print(f"\n=== {title} ({fname}) ===")
        results = list(g.query(query_str))
        for row in results:
            print("  " + " | ".join(str(cell) for cell in row))
        print(f"Total rows: {len(results)}")


if __name__ == "__main__":
    main()
