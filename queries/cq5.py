#!/usr/bin/env python3
"""
Competency Question 5 (CQ5) — Python with Owlready2
===================================================
Formalism: Python with Owlready2 (Reasoning + Statistical Computation)
Why Owlready2 fits: Requires OWL 2 reasoner classification (ExplicitTrack)
                    combined with per-artist proportional computation.

Question:
    For each artist in the knowledge base, what is their total track count,
    how many tracks are classified as explicit (ExplicitTrack), what is their
    explicit track percentage, and which artists have a 100% clean catalog?

How to Run:
    python queries/cq5.py

Expected Output:
    - Eminem: 5/5 explicit (100.0%)
    - Bad Bunny: 2/3 explicit (66.7%)
    - Dido: 1/2 explicit (50.0%, featured/sampled on Stan + Thank You)
    - Rosalía: 1/5 explicit (20.0%)
    - 100% Clean Artists (0.0% explicit): Michael Jackson (10 tracks), Coldplay (9),
      Dua Lipa (5), Daft Punk (5), Queen (4), Taylor Swift (3),
      White Town (1), Big Sean (1), The Beatles (1), Paul McCartney (1),
      Eddie Johns (1), Pharrell Williams (1), Aerosmith (1)
"""

import os
from owlready2 import get_ontology, sync_reasoner


def get_single(entity, prop_name, default=None):
    val = getattr(entity, prop_name, default)
    if val is None:
        return default
    if isinstance(val, (list, set, tuple)):
        return list(val)[0] if len(val) > 0 else default
    return val


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    owl_path = os.path.abspath(os.path.join(here, "..", "ontology", "music_ontology.owl"))
    onto = get_ontology("file://" + owl_path).load()

    # Attempt HermiT reasoner synchronization (falls back cleanly if Java is absent)
    try:
        with onto:
            sync_reasoner(debug=0)
        print("[+] HermiT reasoner synchronized successfully.")
    except Exception as exc:
        print(f"[*] Reasoner skipped locally ({exc}); using ontology assertions + rules.")

    artist_stats = {}
    tracks = list(onto.Track.instances())
    print(f"\n=== CQ5: Artist Lyrical Advisory & Explicit Track Ratio ({len(tracks)} Tracks) ===")

    for trk in tracks:
        is_exp = (onto.ExplicitTrack in trk.INDIRECT_is_a) or bool(get_single(trk, "isExplicit", False))
        performers = getattr(trk, "performedBy", [])
        if not isinstance(performers, list):
            performers = [performers]
        for perf in performers:
            name = get_single(perf, "stageName", getattr(perf, "name", str(perf)))
            artist_stats.setdefault(name, {"total": 0, "explicit": 0, "clean": 0})
            artist_stats[name]["total"] += 1
            if is_exp:
                artist_stats[name]["explicit"] += 1
            else:
                artist_stats[name]["clean"] += 1

    print(f"\n{'Artist':<22} | {'Tracks':<6} | {'Explicit':<8} | {'Clean':<6} | {'Explicit %':<10}")
    print("-" * 64)
    clean_artists = []
    for art, s in sorted(artist_stats.items(), key=lambda x: (x[1]["explicit"] / x[1]["total"], x[1]["total"]), reverse=True):
        pct = (s["explicit"] / s["total"]) * 100.0
        print(f"{art:<22} | {s['total']:<6} | {s['explicit']:<8} | {s['clean']:<6} | {pct:>8.1f}%")
        if s["explicit"] == 0:
            clean_artists.append(f"{art} ({s['total']})")

    print("\n100% Clean Catalog Artists:", ", ".join(clean_artists))


if __name__ == "__main__":
    main()
