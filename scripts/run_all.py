#!/usr/bin/env python3
"""
End-to-End Verification Runner (Empty-Folder Test)
==================================================
Rebuilds the OWL 2 schema, populates the ontology from data/*.csv via Owlready2,
and executes SPARQL (CQ3-CQ4) and Owlready2 (CQ5-CQ6) competency questions.
"""

import os
import subprocess
import sys


def run_step(cmd, cwd):
    print(f"\n>>> Running: {' '.join(cmd)}")
    res = subprocess.run(cmd, cwd=cwd)
    if res.returncode != 0:
        print(f"[!] Step failed with exit code {res.returncode}: {' '.join(cmd)}")
        sys.exit(res.returncode)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.dirname(here)
    py = sys.executable

    run_step([py, os.path.join("scripts", "create_schema.py")], root)
    run_step([py, os.path.join("scripts", "populate_ontology.py")], root)
    run_step([py, os.path.join("queries", "run_sparql.py")], root)
    run_step([py, os.path.join("queries", "cq5.py")], root)
    run_step([py, os.path.join("queries", "cq6.py")], root)

    print("\n" + "=" * 75)
    print("[OK] ALL END-TO-END CHECKS PASSED SUCCESSFULLY!")
    print("=" * 75)


if __name__ == "__main__":
    main()
