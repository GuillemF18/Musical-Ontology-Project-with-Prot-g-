#!/usr/bin/env python3
"""
Music Ontology Population Pipeline (Owlready2 + CSV Fragment)
=============================================================
In accordance with Section 3 and Section 6 of the Final Submission Guidelines:
- Loads the OWL 2 schema (../ontology/music_schema.owl) using Owlready2
- Reads the curated dataset CSV fragment from ../data/*.csv
- Populates individuals with explicit types, object property facts (including
  bidirectional inverse assertions), and typed data property values
- Adds owl:AllDifferent axioms for countable sets (Open World Assumption)
- Adds closure axioms (hasTrack only { ... }) for closed releases to enable
  CleanRelease / Album / EP / Single classification
- Saves the populated ontology in RDF/XML format (../ontology/music_ontology.owl)
"""

import csv
import datetime
import os
from owlready2 import get_ontology, AllDifferent, OneOf, locstr


def parse_date(val):
    if not val:
        return None
    y, m, d = [int(x) for x in val.strip().split("-")]
    return datetime.date(y, m, d)


def parse_datetime(val):
    if not val:
        return None
    s = val.strip().replace("Z", "+00:00")
    return datetime.datetime.fromisoformat(s)


def split_semi(val):
    if not val:
        return []
    return [x.strip() for x in val.split(";") if x.strip()]


def read_csv(path):
    with open(path, "r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def get_or_create(cls, ind_id, label_text=None):
    existing = cls.namespace.world[cls.namespace.base_iri + ind_id]
    if existing is not None:
        if cls not in existing.is_a:
            existing.is_a.append(cls)
        if label_text and not existing.label:
            existing.label = [locstr(label_text, lang="en")]
        return existing
    ind = cls(ind_id)
    if label_text:
        ind.label = [locstr(label_text, lang="en")]
    return ind


def populate_ontology():
    here = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(here)

    schema_path = os.path.join(project_root, "ontology", "music_schema.owl")
    output_path = os.path.join(project_root, "ontology", "music_ontology.owl")
    data_dir = os.path.join(project_root, "data")

    if not os.path.exists(schema_path):
        raise FileNotFoundError(f"Schema not found at {schema_path}. Run create_schema.py first.")

    print(f"[+] Loading OWL 2 schema via Owlready2: {schema_path}")
    onto = get_ontology("file://" + os.path.abspath(schema_path)).load()

    places_rows = read_csv(os.path.join(data_dir, "places.csv"))
    ag_rows = read_csv(os.path.join(data_dir, "awards_genres.csv"))
    artists_rows = read_csv(os.path.join(data_dir, "artists.csv"))
    releases_rows = read_csv(os.path.join(data_dir, "releases.csv"))
    tracks_rows = read_csv(os.path.join(data_dir, "tracks.csv"))
    events_rows = read_csv(os.path.join(data_dir, "events.csv"))

    entities = {}
    # Pre-register definitional individuals already in the schema
    for ind in onto.individuals():
        entities[ind.name] = ind

    tracks_list = []
    solo_artists_list = []
    music_groups_list = []
    record_labels_list = []
    releases_list = []
    venues_list = []
    awards_list = [ind for ind in onto.Award.instances()]
    genres_list = []

    with onto:
        # ---------------------------------------------------------------------
        # 1. PLACES (Countries, Cities, Venues)
        # ---------------------------------------------------------------------
        for row in places_rows:
            cls = getattr(onto, row["type"])
            ind = get_or_create(cls, row["id"], row["placeName"])
            ind.placeName = row["placeName"]
            if row["maximumCapacity"]:
                ind.maximumCapacity = int(row["maximumCapacity"])
            entities[row["id"]] = ind
            if row["type"] == "Venue":
                venues_list.append(ind)

        for row in places_rows:
            if row["locatedIn"]:
                ind = entities[row["id"]]
                parent = entities[row["locatedIn"]]
                if parent not in ind.locatedIn:
                    ind.locatedIn.append(parent)

        # ---------------------------------------------------------------------
        # 2. AWARDS & GENRES
        # ---------------------------------------------------------------------
        for row in ag_rows:
            cls = getattr(onto, row["type"])
            ind = get_or_create(cls, row["id"], row["name"])
            if row["type"] == "Genre":
                ind.genreName = row["name"]
                genres_list.append(ind)
            else:
                ind.awardName = row["name"]
                if ind not in awards_list:
                    awards_list.append(ind)
            entities[row["id"]] = ind

        # ---------------------------------------------------------------------
        # 3. ARTISTS, BANDS & RECORD LABELS
        # ---------------------------------------------------------------------
        for row in artists_rows:
            cls = getattr(onto, row["type"])
            ind = get_or_create(cls, row["id"], row["stageName"])
            ind.stageName = row["stageName"]
            if row["realName"]:
                ind.realName = row["realName"]
            if row["birthDate"]:
                ind.birthDate = parse_date(row["birthDate"])
            if row["monthlyListeners"]:
                ind.monthlyListeners = int(row["monthlyListeners"])
            if row["instagramUri"]:
                ind.instagramUri = row["instagramUri"]

            entities[row["id"]] = ind
            if row["type"] == "SoloArtist":
                solo_artists_list.append(ind)
            elif row["type"] in ("MusicGroup", "Organization"):
                music_groups_list.append(ind)
            elif row["type"] == "RecordLabel":
                record_labels_list.append(ind)

        for row in artists_rows:
            ind = entities[row["id"]]
            if row["signedBy"]:
                lbl = entities[row["signedBy"]]
                if lbl not in ind.signedBy:
                    ind.signedBy.append(lbl)
                if ind not in lbl.signsAgent:
                    lbl.signsAgent.append(ind)

            for grp_id in split_semi(row["memberOf"]):
                grp = entities[grp_id]
                if grp not in ind.isMemberOf:
                    ind.isMemberOf.append(grp)
                if ind not in grp.hasMember:
                    grp.hasMember.append(ind)

            for g_id in split_semi(row["genres"]):
                g_ind = entities[g_id]
                if g_ind not in ind.hasGenre:
                    ind.hasGenre.append(g_ind)

            for aw_id in split_semi(row["awards"]):
                aw_ind = entities[aw_id]
                if aw_ind not in ind.awardedWith:
                    ind.awardedWith.append(aw_ind)
                if ind not in aw_ind.conferredTo:
                    aw_ind.conferredTo.append(ind)

            for col_id in split_semi(row["collaboratesWith"]):
                col_ind = entities[col_id]
                if col_ind not in ind.collaboratesWith:
                    ind.collaboratesWith.append(col_ind)
                if ind not in col_ind.collaboratesWith:
                    col_ind.collaboratesWith.append(ind)

        # ---------------------------------------------------------------------
        # 4. RELEASES (Albums, EPs, Singles, Release)
        # ---------------------------------------------------------------------
        release_tracks_map = {}
        release_close_map = {}

        for row in releases_rows:
            cls = getattr(onto, row["assertedType"])
            rel = get_or_create(cls, row["id"], row["title"])
            rel.title = row["title"]
            rel.releaseDate = parse_date(row["releaseDate"])
            rel.upcCode = row["upcCode"]
            rel.trackCount = int(row["trackCount"])
            if row["coverArtUri"]:
                rel.coverArtUri = row["coverArtUri"]

            for perf_id in split_semi(row["performedBy"]):
                perf = entities[perf_id]
                if perf not in rel.performedBy:
                    rel.performedBy.append(perf)
                if rel not in perf.performsWork:
                    perf.performsWork.append(rel)

            if row["publishedBy"]:
                lbl = entities[row["publishedBy"]]
                if lbl not in rel.publishedBy:
                    rel.publishedBy.append(lbl)
                if rel not in lbl.publishes:
                    lbl.publishes.append(rel)

            for g_id in split_semi(row["genres"]):
                g_ind = entities[g_id]
                if g_ind not in rel.hasGenre:
                    rel.hasGenre.append(g_ind)

            entities[row["id"]] = rel
            releases_list.append(rel)
            release_tracks_map[row["id"]] = []
            release_close_map[row["id"]] = (row["closeTracks"].strip().lower() == "true")

        # ---------------------------------------------------------------------
        # 5. TRACKS
        # ---------------------------------------------------------------------
        for row in tracks_rows:
            trk = get_or_create(onto.Track, row["id"], row["title"])
            trk.title = row["title"]
            trk.durationSeconds = int(row["durationSeconds"])
            trk.tempoBPM = int(row["tempoBPM"])
            trk.isrcCode = row["isrcCode"]
            trk.isExplicit = (row["isExplicit"].strip().lower() == "true")
            trk.lyrics = row["lyrics"]

            for rel_id in split_semi(row["releaseIds"]):
                rel = entities[rel_id]
                if rel not in trk.isPartOf:
                    trk.isPartOf.append(rel)
                if trk not in rel.hasTrack:
                    rel.hasTrack.append(trk)
                release_tracks_map[rel_id].append(trk)

            for perf_id in split_semi(row["performedBy"]):
                perf = entities[perf_id]
                if perf not in trk.performedBy:
                    trk.performedBy.append(perf)
                if trk not in perf.performsWork:
                    perf.performsWork.append(trk)

            for comp_id in split_semi(row["composedBy"]):
                comp = entities[comp_id]
                if comp not in trk.composedBy:
                    trk.composedBy.append(comp)
                if trk not in comp.composesWork:
                    comp.composesWork.append(trk)

            for prod_id in split_semi(row["producedBy"]):
                prod = entities[prod_id]
                if prod not in trk.producedBy:
                    trk.producedBy.append(prod)
                if trk not in prod.producesWork:
                    prod.producesWork.append(trk)

            for g_id in split_semi(row["genres"]):
                g_ind = entities[g_id]
                if g_ind not in trk.hasGenre:
                    trk.hasGenre.append(g_ind)

            entities[row["id"]] = trk
            tracks_list.append(trk)

        # Second pass on tracks for sampling & covers
        for row in tracks_rows:
            trk = entities[row["id"]]
            for samp_id in split_semi(row["samples"]):
                samp = entities[samp_id]
                if samp not in trk.samples:
                    trk.samples.append(samp)
                if trk not in samp.isSampledBy:
                    samp.isSampledBy.append(trk)
            for cov_id in split_semi(row["isCoverOf"]):
                orig = entities[cov_id]
                trk.isCoverOf = orig
                if trk not in orig.hasCover:
                    orig.hasCover.append(trk)

        # Closure axioms for 'only' (Open World Assumption support for CleanRelease / EP / Single / Album)
        closed_count = 0
        for rel_id, is_closed in release_close_map.items():
            if is_closed and release_tracks_map[rel_id]:
                rel = entities[rel_id]
                rel.is_a.append(onto.hasTrack.only(OneOf(release_tracks_map[rel_id])))
                closed_count += 1

        # ---------------------------------------------------------------------
        # 6. MUSIC EVENTS (Tours, Festivals, LivePerformances)
        # ---------------------------------------------------------------------
        # Create Tours & Festivals first, then LivePerformances
        for row in events_rows:
            if row["type"] in ("Tour", "Festival"):
                cls = getattr(onto, row["type"])
                ev = get_or_create(cls, row["id"], row["label"])
                ev.startDate = parse_datetime(row["startDate"])
                if row["endDate"]:
                    ev.endDate = parse_datetime(row["endDate"])
                if row["heldAt"]:
                    v = entities[row["heldAt"]]
                    ev.heldAt = v
                    if ev not in v.hostsEvent:
                        v.hostsEvent.append(ev)
                entities[row["id"]] = ev

        for row in events_rows:
            if row["type"] == "LivePerformance":
                ev = get_or_create(onto.LivePerformance, row["id"], row["label"])
                ev.startDate = parse_datetime(row["startDate"])
                if row["endDate"]:
                    ev.endDate = parse_datetime(row["endDate"])
                if row["ticketPrice"]:
                    ev.ticketPrice = float(row["ticketPrice"])
                if row["heldAt"]:
                    v = entities[row["heldAt"]]
                    ev.heldAt = v
                    if ev not in v.hostsEvent:
                        v.hostsEvent.append(ev)
                if row["belongsToTour"]:
                    t = entities[row["belongsToTour"]]
                    ev.belongsToTour = t
                    if ev not in t.hasPerformance:
                        t.hasPerformance.append(ev)
                entities[row["id"]] = ev

        # ---------------------------------------------------------------------
        # 7. UNIQUE NAME ASSUMPTION (owl:AllDifferent)
        # ---------------------------------------------------------------------
        AllDifferent(tracks_list)
        AllDifferent(solo_artists_list)
        AllDifferent(music_groups_list)
        AllDifferent(record_labels_list)
        AllDifferent(releases_list)
        AllDifferent(venues_list)
        AllDifferent(awards_list)
        AllDifferent(genres_list)

    onto.save(file=output_path, format="rdfxml")

    # Materialize inverse object property triples and symmetric pairs so every
    # property has direct usage and non-reasoning SPARQL queries work in both directions.
    import rdflib
    from rdflib.namespace import OWL, RDF
    g = rdflib.Graph()
    g.parse(output_path, format="xml")
    added_inv = 0
    for p1, _, p2 in list(g.triples((None, OWL.inverseOf, None))):
        for s, _, o in list(g.triples((None, p1, None))):
            if (o, p2, s) not in g:
                g.add((o, p2, s))
                added_inv += 1
        for s, _, o in list(g.triples((None, p2, None))):
            if (o, p1, s) not in g:
                g.add((o, p1, s))
                added_inv += 1
    for p_sym in g.subjects(RDF.type, OWL.SymmetricProperty):
        for s, _, o in list(g.triples((None, p_sym, None))):
            if (o, p_sym, s) not in g:
                g.add((o, p_sym, s))
                added_inv += 1
    g.serialize(destination=output_path, format="xml")

    print(f"[+] Populated ontology saved in RDF/XML -> {output_path} ({len(g)} triples, +{added_inv} inverse/symmetric assertions)")
    print(f"    - Total Individuals: {len(list(onto.individuals()))}")
    print(f"    - Tracks: {len(tracks_list)}, Releases: {len(releases_list)} ({closed_count} closed via 'only')")
    print(f"    - SoloArtists: {len(solo_artists_list)}, Groups/Orgs: {len(music_groups_list)}, Labels: {len(record_labels_list)}")
    print(f"    - Venues: {len(venues_list)}, Awards: {len(awards_list)}, Genres: {len(genres_list)}")
    return output_path


if __name__ == "__main__":
    populate_ontology()
