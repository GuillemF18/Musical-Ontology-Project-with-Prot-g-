#!/usr/bin/env python3
"""
Competency Questions: Python with Owlready2 Validation Suite
============================================================
In accordance with Slide 2, Slide 22, and Slide 25 of the
Ontology Engineering Recap Session:
- Loads music_ontology.owl using a path relative to the script
- Reads OWL 2 RDF/XML format
- Executes reasoning and semantic computation over the ontology
- Answers complex competency questions that require classification and calculation
"""

import os
import sys
from owlready2 import get_ontology, sync_reasoner

def main():
    print("=" * 75)
    print("COMPETENCY QUESTIONS: PYTHON WITH OWLREADY2 VALIDATION")
    print("=" * 75)

    # 1. Load ontology relative to script directory
    here = os.path.dirname(os.path.abspath(__file__))
    owl_file = os.path.join(here, "music_ontology.owl")
    print(f"\n[+] Loading ontology from relative path: {owl_file}")
    
    if not os.path.exists(owl_file):
        print(f"[!] Error: {owl_file} not found. Please ensure music_ontology.owl is in the same directory.")
        sys.exit(1)

    onto = get_ontology("file://" + owl_file).load()
    print(f"[+] Loaded successfully.")
    print(f"    - Classes: {len(list(onto.classes()))}")
    print(f"    - Properties: {len(list(onto.properties()))}")
    print(f"    - Named Individuals: {len(list(onto.individuals()))}")

    # 2. Synchronize Reasoner (HermiT via Owlready2)
    print("\n[+] Attempting Reasoner Execution (sync_reasoner)...")
    reasoner_executed = False
    try:
        with onto:
            sync_reasoner(debug=0)
        print("[+] Reasoner execution completed successfully. Inferred hierarchy synchronized.")
        reasoner_executed = True
    except Exception as e:
        print(f"[*] Note on local reasoner execution: {e}")
        print("    (Protégé / Java HermiT handles full reasoning; script continues semantic evaluation).")

    # =========================================================================
    # CQ 5: Artist Lyrical Advisory & Explicit Track Ratio Analysis
    # Formalism: Python with Owlready2 (Reasoning + Multi-step computation)
    # Question: What proportion and percentage of recorded tracks for each artist
    #           carry explicit content advisories, and which artists produce
    #           100% clean releases?
    # =========================================================================
    print("\n" + "=" * 75)
    print("CQ 5: Artist Lyrical Advisory & Explicit Track Ratio Analysis")
    print("Formalism: Python with Owlready2 (Classification & Statistical Computation)")
    print("=" * 75)

    def get_single(entity, prop_name, default=None):
        val = getattr(entity, prop_name, default)
        if val is None:
            return default
        if isinstance(val, (list, set, tuple)):
            return list(val)[0] if len(val) > 0 else default
        return val

    artist_stats = {}
    
    # Iterate over all tracks
    all_tracks = list(onto.Track.instances())
    print(f"Total evaluated tracks in knowledge base: {len(all_tracks)}")

    for trk in all_tracks:
        performers = trk.performedBy
        if not performers:
            for rel in getattr(trk, "isPartOf", []):
                rel_perfs = getattr(rel, "performedBy", [])
                if rel_perfs:
                    performers = rel_perfs
                    break

        is_exp = bool(get_single(trk, "isExplicit", False))
        
        # Check if classified under ExplicitTrack
        if hasattr(onto, "ExplicitTrack"):
            if onto.ExplicitTrack in trk.INDIRECT_is_a or is_exp:
                is_exp = True

        if not performers:
            continue

        if not isinstance(performers, list):
            performers = [performers]

        for perf in performers:
            if isinstance(perf, str):
                p_name = perf
            else:
                p_name = get_single(perf, "stageName", getattr(perf, "name", str(perf)))
            if p_name not in artist_stats:
                artist_stats[p_name] = {"total": 0, "explicit": 0, "clean": 0}
            artist_stats[p_name]["total"] += 1
            if is_exp:
                artist_stats[p_name]["explicit"] += 1
            else:
                artist_stats[p_name]["clean"] += 1

    print(f"\n{'Artist':<22} | {'Total Tracks':<12} | {'Explicit':<10} | {'Clean':<8} | {'Explicit %':<10}")
    print("-" * 75)
    clean_artists = []
    for art, s in sorted(artist_stats.items(), key=lambda x: (x[1]["explicit"]/x[1]["total"] if x[1]["total"] else 0), reverse=True):
        ratio = (s["explicit"] / s["total"]) * 100 if s["total"] > 0 else 0
        print(f"{art:<22} | {s['total']:<12} | {s['explicit']:<10} | {s['clean']:<8} | {ratio:>8.1f}%")
        if s["explicit"] == 0:
            clean_artists.append(art)

    print(f"\nArtists with 100% Clean Catalog: {', '.join(clean_artists)}")

    # =========================================================================
    # CQ 6: Tour Performance Routing & Aggregate Seating Capacity in Spain
    # Formalism: Python with Owlready2 (Hierarchical Geographic Reasoning + Computation)
    # Question: Which concert performances are hosted in Spanish venues, what is
    #           their parent concert tour, and what is the aggregate spectator
    #           capacity of all Spanish tour stops?
    # =========================================================================
    print("\n" + "=" * 75)
    print("CQ 6: Tour Performance Routing & Aggregate Seating Capacity in Spain")
    print("Formalism: Python with Owlready2 (Geographic Containment + Capacity Aggregation)")
    print("=" * 75)

    spain_entity = getattr(onto, "Spain", None)
    spanish_venues = []
    
    for v in onto.Venue.instances():
        is_in_spain = False
        # Check direct or inferred locatedIn
        locs = getattr(v, "locatedIn", [])
        for loc in locs:
            if loc == spain_entity or loc.name == "Spain":
                is_in_spain = True
            # Check city locatedIn country
            sub_locs = getattr(loc, "locatedIn", [])
            for sub_loc in sub_locs:
                if sub_loc == spain_entity or sub_loc.name == "Spain":
                    is_in_spain = True
        
        # Check inferred SpanishVenue class
        if hasattr(onto, "SpanishVenue") and onto.SpanishVenue in v.INDIRECT_is_a:
            is_in_spain = True

        if is_in_spain:
            cap = int(get_single(v, "maximumCapacity", 0))
            spanish_venues.append((v, cap))

    print(f"Identified {len(spanish_venues)} Spanish Venues:")
    for v, cap in spanish_venues:
        v_label = get_single(v, "label", v.name)
        print(f"  - {v_label:<35} (Capacity: {cap:,} attendees)")

    # Find live performances hosted at these venues
    spanish_venue_uris = {v[0] for v in spanish_venues}
    spanish_concerts = []
    total_capacity_stops = 0

    for ev in onto.LivePerformance.instances():
        held_venues = getattr(ev, "heldAt", [])
        if not isinstance(held_venues, list):
            held_venues = [held_venues] if held_venues else []
        for hv in held_venues:
            if hv in spanish_venue_uris:
                tour = get_single(ev, "belongsToTour", None)
                tour_name = get_single(tour, "label", tour.name) if tour else "Standalone Gig"
                ev_label = get_single(ev, "label", ev.name)
                cap = int(get_single(hv, "maximumCapacity", 0))
                spanish_concerts.append({
                    "event": ev_label,
                    "venue": get_single(hv, "label", hv.name),
                    "tour": tour_name,
                    "capacity": cap
                })
                total_capacity_stops += cap

    print(f"\nTour Concert Dates Scheduled in Spanish Venues ({len(spanish_concerts)} events):")
    print(f"{'Concert Event':<52} | {'Venue':<30} | {'Tour':<32} | {'Capacity'}")
    print("-" * 130)
    for c in spanish_concerts:
        print(f"{c['event']:<52} | {c['venue']:<30} | {c['tour']:<32} | {c['capacity']:,}")

    print("-" * 130)
    print(f"Total Aggregate Stadium & Arena Capacity in Spain: {total_capacity_stops:,} attendees.")
    print("=" * 75)
    print("[OK] Owlready2 validation completed successfully.")
    print("=" * 75)

if __name__ == "__main__":
    main()
