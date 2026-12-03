#!/usr/bin/env python3
"""
Competency Question 6 (CQ6) — Python with Owlready2
===================================================
Formalism: Python with Owlready2 (Transitive Geographic Reasoning + Aggregation)
Why Owlready2 fits: Combines transitive geographic containment reasoning
                    (Venue -> City -> Country / SpanishVenue) with relational
                    aggregation of concert stops and spectator capacities.

Question:
    Which concert performances are hosted in Spanish venues (SpanishVenue),
    which organized tour do they belong to, and what is the cumulative
    spectator capacity across all Spanish tour & festival stops?

How to Run:
    python queries/cq6.py

Expected Output:
    4 Spanish Venues (Palau Sant Jordi: 17,960; Estadi Olímpic Lluís Companys: 55,926;
    Parc del Fòrum: 65,000; Santiago Bernabéu Stadium: 81,044).
    4 Concert Events in Spain -> Total Aggregate Capacity: 219,930 attendees.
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


def is_located_in_spain(place, spain_ind):
    if place is None:
        return False
    if hasattr(place, "INDIRECT_is_a") and getattr(place.namespace.ontology, "SpanishVenue", None) in place.INDIRECT_is_a:
        return True
    locs = getattr(place, "locatedIn", [])
    if not isinstance(locs, list):
        locs = [locs]
    for loc in locs:
        if loc == spain_ind or getattr(loc, "name", "") == "Spain":
            return True
        sub_locs = getattr(loc, "locatedIn", [])
        if not isinstance(sub_locs, list):
            sub_locs = [sub_locs]
        for sub in sub_locs:
            if sub == spain_ind or getattr(sub, "name", "") == "Spain":
                return True
    return False


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    owl_path = os.path.abspath(os.path.join(here, "..", "ontology", "music_ontology.owl"))
    onto = get_ontology("file://" + owl_path).load()

    try:
        with onto:
            sync_reasoner(debug=0)
        print("[+] HermiT reasoner synchronized successfully.")
    except Exception as exc:
        print(f"[*] Reasoner skipped locally ({exc}); evaluating transitive containment directly.")

    spain = getattr(onto, "Spain", None)
    spanish_venues = []
    for v in onto.Venue.instances():
        if is_located_in_spain(v, spain):
            cap = int(get_single(v, "maximumCapacity", 0))
            spanish_venues.append((v, cap))

    spanish_venues.sort(key=lambda x: x[1], reverse=True)
    print(f"\n=== CQ6: Spanish Venue & Tour Capacity Analytics ({len(spanish_venues)} Venues) ===")
    for v, cap in spanish_venues:
        print(f"  - {get_single(v, 'placeName', v.name):<32} | Capacity: {cap:>7,}")

    spanish_venue_set = {v for v, _ in spanish_venues}
    total_capacity = 0
    events_found = []

    for ev in onto.LivePerformance.instances():
        venues = getattr(ev, "heldAt", [])
        if not isinstance(venues, list):
            venues = [venues] if venues else []
        for v in venues:
            if v in spanish_venue_set:
                cap = int(get_single(v, "maximumCapacity", 0))
                tour = get_single(ev, "belongsToTour", None)
                tour_label = get_single(tour, "label", tour.name) if tour else "Festival / Standalone"
                events_found.append((get_single(ev, "label", ev.name), get_single(v, "placeName", v.name), str(tour_label), cap))
                total_capacity += cap

    events_found.sort(key=lambda x: x[3], reverse=True)
    print(f"\nConcert Events Hosted in Spain ({len(events_found)} events):")
    print(f"{'Concert Event':<52} | {'Venue':<30} | {'Tour':<31} | {'Capacity'}")
    print("-" * 130)
    for ev_name, v_name, t_name, cap in events_found:
        print(f"{ev_name:<52} | {v_name:<30} | {t_name:<31} | {cap:>8,}")
    print("-" * 130)
    print(f"Total Aggregate Spectator Capacity in Spain: {total_capacity:,} attendees.")


if __name__ == "__main__":
    main()
