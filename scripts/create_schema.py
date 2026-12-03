#!/usr/bin/env python3
"""
Music Ontology Schema Builder (TBox + Definitional Individuals)
===============================================================
Constructs the formal W3C OWL 2 DL schema for the Music Industry & Live
Performance Analytics domain and serializes it in RDF/XML format to:
    ../ontology/music_schema.owl

Includes:
- 6 mutually disjoint top-level classes with 3+ levels of depth
- Disjointness and coverage (owl:disjointUnionOf) axioms
- 16 Defined Classes (owl:equivalentClass) spanning all 8 OWL 2 constructs:
  cardinality, value, data range, existential, universal, complement,
  nominals (oneOf), and nested expressions
- 27 Object Properties (100% domain/range, inverse pairs, symmetric,
  transitive, functional, inverse functional, asymmetric, irreflexive)
- 22 Functional Data Properties (100% domain/range, typed XSD literals)
- Definitional individuals required by value and nominal restrictions
"""

import os
from rdflib import Graph, Literal, Namespace, RDF, RDFS, OWL, XSD, URIRef, BNode
from rdflib.collection import Collection

BASE_URI = "http://www.semanticweb.org/ontologies/2026/music-ontology#"
MO = Namespace(BASE_URI)


def create_schema(output_path=None):
    here = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(here)
    if output_path is None:
        output_path = os.path.join(project_root, "ontology", "music_schema.owl")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    g = Graph()
    g.bind("mo", MO)
    g.bind("owl", OWL)
    g.bind("rdf", RDF)
    g.bind("rdfs", RDFS)
    g.bind("xsd", XSD)

    ontology_uri = URIRef(BASE_URI.rstrip("#"))
    g.add((ontology_uri, RDF.type, OWL.Ontology))
    g.add((ontology_uri, RDFS.label, Literal("Music Information Representation and Live Entertainment Analytics Ontology (Schema)", lang="en")))
    g.add((ontology_uri, RDFS.comment, Literal(
        "Formal W3C OWL 2 DL schema modeling musical agents, recorded works, releases, "
        "tracks, live events, venues, geographic locations, genres, and awards.",
        lang="en"
    )))
    g.add((ontology_uri, OWL.versionInfo, Literal("2.1.0", datatype=XSD.string)))

    # =========================================================================
    # 1. PRIMITIVE CLASSES & ASSERTED TAXONOMY
    # =========================================================================
    primitive_classes = {
        "Agent": ("Autonomous entity capable of performing, composing, producing, or publishing musical works.", OWL.Thing),
        "SoloArtist": ("An individual human musician, composer, producer, or performer.", MO.Agent),
        "Organization": ("A formal social collective or legal corporation in the music industry.", MO.Agent),
        "RecordLabel": ("A commercial company responsible for recording, publishing, and distributing music releases.", MO.Organization),

        "MusicalWork": ("An intellectual, artistic, or acoustic musical creation.", OWL.Thing),
        "Release": ("A commercial or public musical publication packaging one or more tracks.", MO.MusicalWork),
        "Track": ("An individual recorded audio song or distinct piece of music.", MO.MusicalWork),

        "MusicEvent": ("A temporal occurrence in which musical works are performed or showcased.", OWL.Thing),
        "LivePerformance": ("An individual concert, gig, or live stage performance.", MO.MusicEvent),
        "Tour": ("A planned sequence of live performances across multiple venues by an artist or group.", MO.MusicEvent),
        "Festival": ("A large-scale multi-day musical gathering hosting performances by multiple artists.", MO.MusicEvent),

        "Place": ("A physical or administrative geographic space.", OWL.Thing),
        "Venue": ("An architectural structure, arena, stadium, concert hall, or outdoor space hosting live events.", MO.Place),
        "Location": ("An administrative territorial entity.", MO.Place),
        "Country": ("A sovereign political nation or country.", MO.Location),
        "City": ("An urban municipality located within a country.", MO.Location),

        "Genre": ("A conventional category identifying pieces of music as belonging to a shared aesthetic tradition.", OWL.Thing),
        "Award": ("A formal distinction, accolade, or recognition conferred upon an artist or musical work.", OWL.Thing),
    }

    for c_name, (comment, superclass) in primitive_classes.items():
        c_uri = MO[c_name]
        g.add((c_uri, RDF.type, OWL.Class))
        g.add((c_uri, RDFS.label, Literal(c_name, lang="en")))
        g.add((c_uri, RDFS.comment, Literal(comment, lang="en")))
        g.add((c_uri, RDFS.subClassOf, superclass))

    # =========================================================================
    # 2. DISJOINTNESS & COVERAGE AXIOMS (ONLY WHERE DOMAIN-TRUE)
    # =========================================================================
    def add_all_disjoint(class_uris, name):
        node = URIRef(f"{BASE_URI}AllDisjoint_{name}")
        g.add((node, RDF.type, OWL.AllDisjointClasses))
        c = Collection(g, None, class_uris)
        g.add((node, OWL.members, c.uri))

    # Top-level branches are mutually disjoint
    add_all_disjoint([MO.Agent, MO.MusicalWork, MO.MusicEvent, MO.Place, MO.Genre, MO.Award], "TopLevel")

    # Coverage axioms (DisjointUnionOf): subclasses exhaust parent and are disjoint
    c_agent_union = Collection(g, None, [MO.SoloArtist, MO.Organization])
    g.add((MO.Agent, OWL.disjointUnionOf, c_agent_union.uri))

    c_release_union = Collection(g, None, [MO.Album, MO.EP, MO.Single])
    g.add((MO.Release, OWL.disjointUnionOf, c_release_union.uri))

    # Pairwise and branch disjointness
    g.add((MO.SoloArtist, OWL.disjointWith, MO.Organization))
    g.add((MO.MusicGroup, OWL.disjointWith, MO.RecordLabel))
    g.add((MO.Release, OWL.disjointWith, MO.Track))
    add_all_disjoint([MO.Album, MO.EP, MO.Single], "ReleaseFormats")
    add_all_disjoint([MO.LivePerformance, MO.Tour, MO.Festival], "MusicEvents")
    g.add((MO.Venue, OWL.disjointWith, MO.Location))
    g.add((MO.Country, OWL.disjointWith, MO.City))

    # =========================================================================
    # 3. OBJECT PROPERTIES (27 PROPERTIES, 100% DOMAIN & RANGE)
    # =========================================================================
    agent_or_work = BNode()
    g.add((agent_or_work, RDF.type, OWL.Class))
    c_aow = Collection(g, None, [MO.Agent, MO.MusicalWork])
    g.add((agent_or_work, OWL.unionOf, c_aow.uri))

    obj_properties = {
        "isMemberOf": {
            "label": "is member of",
            "comment": "Relates an individual solo artist to the music group or band they belong to.",
            "domain": MO.SoloArtist,
            "range": MO.MusicGroup,
            "inverse": "hasMember",
            "is_asymmetric": True,
            "is_irreflexive": True,
        },
        "hasMember": {
            "label": "has member",
            "comment": "Relates a music group or band to its constituent individual solo artists.",
            "domain": MO.MusicGroup,
            "range": MO.SoloArtist,
            "inverse": "isMemberOf",
            "is_asymmetric": True,
            "is_irreflexive": True,
        },
        "signedBy": {
            "label": "signed by",
            "comment": "Relates an agent (artist or band) to the record label company under contract.",
            "domain": MO.Agent,
            "range": MO.RecordLabel,
            "inverse": "signsAgent",
            "is_asymmetric": True,
            "is_irreflexive": True,
        },
        "signsAgent": {
            "label": "signs agent",
            "comment": "Relates a record label to an agent under its recording roster.",
            "domain": MO.RecordLabel,
            "range": MO.Agent,
            "inverse": "signedBy",
            "is_asymmetric": True,
            "is_irreflexive": True,
        },
        "publishedBy": {
            "label": "published by",
            "comment": "Relates a commercial musical release to the record label that published it.",
            "domain": MO.Release,
            "range": MO.RecordLabel,
            "inverse": "publishes",
            "is_asymmetric": True,
            "is_irreflexive": True,
        },
        "publishes": {
            "label": "publishes",
            "comment": "Relates a record label to a musical release it commercially publishes.",
            "domain": MO.RecordLabel,
            "range": MO.Release,
            "inverse": "publishedBy",
            "is_asymmetric": True,
            "is_irreflexive": True,
        },
        "isPartOf": {
            "label": "is part of",
            "comment": "Meronymic relation linking an individual audio track to its parent release.",
            "domain": MO.Track,
            "range": MO.Release,
            "inverse": "hasTrack",
            "is_asymmetric": True,
            "is_irreflexive": True,
        },
        "hasTrack": {
            "label": "has track",
            "comment": "Container relation linking a musical release to an audio track it contains.",
            "domain": MO.Release,
            "range": MO.Track,
            "inverse": "isPartOf",
            "is_asymmetric": True,
            "is_irreflexive": True,
        },
        "producedBy": {
            "label": "produced by",
            "comment": "Relates a musical work (track or release) to its record producer agent.",
            "domain": MO.MusicalWork,
            "range": MO.Agent,
            "inverse": "producesWork",
            "is_asymmetric": True,
            "is_irreflexive": True,
        },
        "producesWork": {
            "label": "produces work",
            "comment": "Relates a music producer agent to a musical work produced.",
            "domain": MO.Agent,
            "range": MO.MusicalWork,
            "inverse": "producedBy",
            "is_asymmetric": True,
            "is_irreflexive": True,
        },
        "composedBy": {
            "label": "composed by",
            "comment": "Relates an audio track to the songwriter or composer agent who wrote it.",
            "domain": MO.Track,
            "range": MO.Agent,
            "inverse": "composesWork",
            "is_asymmetric": True,
            "is_irreflexive": True,
        },
        "composesWork": {
            "label": "composes work",
            "comment": "Relates a composer agent to an audio track composed.",
            "domain": MO.Agent,
            "range": MO.Track,
            "inverse": "composedBy",
            "is_asymmetric": True,
            "is_irreflexive": True,
        },
        "performedBy": {
            "label": "performed by",
            "comment": "Relates a musical work to the performing artist or band.",
            "domain": MO.MusicalWork,
            "range": MO.Agent,
            "inverse": "performsWork",
            "is_asymmetric": True,
            "is_irreflexive": True,
        },
        "performsWork": {
            "label": "performs work",
            "comment": "Relates a musical performing artist or band to a musical work performed.",
            "domain": MO.Agent,
            "range": MO.MusicalWork,
            "inverse": "performedBy",
            "is_asymmetric": True,
            "is_irreflexive": True,
        },
        "collaboratesWith": {
            "label": "collaborates with",
            "comment": "Symmetric relationship representing mutual musical collaboration between agents.",
            "domain": MO.Agent,
            "range": MO.Agent,
            "is_symmetric": True,
            "is_irreflexive": True,
        },
        "samples": {
            "label": "samples",
            "comment": "Relates a track to another audio track whose elements, riffs, or vocals it samples.",
            "domain": MO.Track,
            "range": MO.Track,
            "inverse": "isSampledBy",
            "is_asymmetric": True,
            "is_irreflexive": True,
        },
        "isSampledBy": {
            "label": "is sampled by",
            "comment": "Relates an original audio track to a later track that samples it.",
            "domain": MO.Track,
            "range": MO.Track,
            "inverse": "samples",
            "is_asymmetric": True,
            "is_irreflexive": True,
        },
        "isCoverOf": {
            "label": "is cover of",
            "comment": "Relates a cover version track to the original recorded track.",
            "domain": MO.Track,
            "range": MO.Track,
            "inverse": "hasCover",
            "is_functional": True,
            "is_asymmetric": True,
            "is_irreflexive": True,
        },
        "hasCover": {
            "label": "has cover",
            "comment": "Relates an original track to a recorded cover version.",
            "domain": MO.Track,
            "range": MO.Track,
            "inverse": "isCoverOf",
            "is_inverse_functional": True,
            "is_asymmetric": True,
            "is_irreflexive": True,
        },
        "heldAt": {
            "label": "held at",
            "comment": "Relates a live music event to the performance venue where it takes place.",
            "domain": MO.MusicEvent,
            "range": MO.Venue,
            "inverse": "hostsEvent",
            "is_functional": True,
            "is_asymmetric": True,
            "is_irreflexive": True,
        },
        "hostsEvent": {
            "label": "hosts event",
            "comment": "Relates a venue to a music event hosted.",
            "domain": MO.Venue,
            "range": MO.MusicEvent,
            "inverse": "heldAt",
            "is_inverse_functional": True,
            "is_asymmetric": True,
            "is_irreflexive": True,
        },
        "locatedIn": {
            "label": "located in",
            "comment": "Transitive geographic containment relation (Venue -> City -> Country => Venue locatedIn Country).",
            "domain": MO.Place,
            "range": MO.Location,
            "is_transitive": True,
        },
        "belongsToTour": {
            "label": "belongs to tour",
            "comment": "Relates an individual concert/performance to the larger concert tour it forms part of.",
            "domain": MO.LivePerformance,
            "range": MO.Tour,
            "inverse": "hasPerformance",
            "is_functional": True,
            "is_asymmetric": True,
            "is_irreflexive": True,
        },
        "hasPerformance": {
            "label": "has performance",
            "comment": "Relates a concert tour to an individual live concert performance.",
            "domain": MO.Tour,
            "range": MO.LivePerformance,
            "inverse": "belongsToTour",
            "is_inverse_functional": True,
            "is_asymmetric": True,
            "is_irreflexive": True,
        },
        "hasGenre": {
            "label": "has genre",
            "comment": "Relates an artist, release, or track to its musical genre classification.",
            "domain": agent_or_work,
            "range": MO.Genre,
            "is_asymmetric": True,
            "is_irreflexive": True,
        },
        "awardedWith": {
            "label": "awarded with",
            "comment": "Relates an agent, track, or release to an industry award, distinction, or accolade won.",
            "domain": agent_or_work,
            "range": MO.Award,
            "inverse": "conferredTo",
            "is_asymmetric": True,
            "is_irreflexive": True,
        },
        "conferredTo": {
            "label": "conferred to",
            "comment": "Relates an industry award to the recipient agent or work.",
            "domain": MO.Award,
            "range": agent_or_work,
            "inverse": "awardedWith",
            "is_asymmetric": True,
            "is_irreflexive": True,
        },
    }

    for p_name, p_info in obj_properties.items():
        p_uri = MO[p_name]
        g.add((p_uri, RDF.type, OWL.ObjectProperty))
        g.add((p_uri, RDFS.label, Literal(p_info["label"], lang="en")))
        g.add((p_uri, RDFS.comment, Literal(p_info["comment"], lang="en")))
        g.add((p_uri, RDFS.domain, p_info["domain"]))
        g.add((p_uri, RDFS.range, p_info["range"]))
        if p_info.get("is_functional"):
            g.add((p_uri, RDF.type, OWL.FunctionalProperty))
        if p_info.get("is_inverse_functional"):
            g.add((p_uri, RDF.type, OWL.InverseFunctionalProperty))
        if p_info.get("is_symmetric"):
            g.add((p_uri, RDF.type, OWL.SymmetricProperty))
        if p_info.get("is_asymmetric"):
            g.add((p_uri, RDF.type, OWL.AsymmetricProperty))
        if p_info.get("is_transitive"):
            g.add((p_uri, RDF.type, OWL.TransitiveProperty))
        if p_info.get("is_irreflexive"):
            g.add((p_uri, RDF.type, OWL.IrreflexiveProperty))
        if p_info.get("inverse"):
            g.add((p_uri, OWL.inverseOf, MO[p_info["inverse"]]))

    # =========================================================================
    # 4. DATA PROPERTIES (22 FUNCTIONAL PROPERTIES, 100% DOMAIN & RANGE)
    # =========================================================================
    data_properties = {
        "title": ("Official title of an audio track or musical release.", MO.MusicalWork, XSD.string),
        "durationSeconds": ("Total playback duration in seconds.", MO.Track, XSD.integer),
        "tempoBPM": ("Musical tempo measured in Beats Per Minute (BPM).", MO.Track, XSD.integer),
        "isrcCode": ("International Standard Recording Code (ISRC).", MO.Track, XSD.string),
        "lyrics": ("Lyrical text or representative snippet.", MO.Track, XSD.string),
        "isExplicit": ("Boolean flag denoting explicit parental advisory content.", MO.Track, XSD.boolean),

        "releaseDate": ("Official international commercial release date.", MO.Release, XSD.date),
        "upcCode": ("Universal Product Code / EAN commercial barcode.", MO.Release, XSD.string),
        "trackCount": ("Total number of audio tracks packaged in the release.", MO.Release, XSD.integer),
        "coverArtUri": ("Public web URL string pointing to high-resolution album artwork.", MO.Release, XSD.string),

        "stageName": ("Public performing or artistic stage name.", MO.Agent, XSD.string),
        "realName": ("Legal birth name of a solo artist.", MO.SoloArtist, XSD.string),
        "birthDate": ("Date of birth for an individual human musician.", MO.SoloArtist, XSD.date),
        "instagramUri": ("Official Instagram social profile URL string.", MO.Agent, XSD.string),
        "monthlyListeners": ("Aggregate monthly public listeners or fan followers.", MO.Agent, XSD.integer),

        "startDate": ("Start date-time timestamp of an event or tour.", MO.MusicEvent, XSD.dateTime),
        "endDate": ("Ending date-time timestamp of an event or tour.", MO.MusicEvent, XSD.dateTime),
        "maximumCapacity": ("Maximum seating or spectator capacity of a venue.", MO.Venue, XSD.integer),
        "ticketPrice": ("Standard or base general admission ticket price.", MO.LivePerformance, XSD.decimal),

        "placeName": ("Official geographic or architectural name of a place.", MO.Place, XSD.string),
        "genreName": ("Canonical name of a musical genre or style.", MO.Genre, XSD.string),
        "awardName": ("Official title of a music industry award or distinction.", MO.Award, XSD.string),
    }

    for dp_name, (comment, domain, rng) in data_properties.items():
        dp_uri = MO[dp_name]
        g.add((dp_uri, RDF.type, OWL.DatatypeProperty))
        g.add((dp_uri, RDF.type, OWL.FunctionalProperty))
        g.add((dp_uri, RDFS.label, Literal(dp_name, lang="en")))
        g.add((dp_uri, RDFS.comment, Literal(comment, lang="en")))
        g.add((dp_uri, RDFS.domain, domain))
        g.add((dp_uri, RDFS.range, rng))

    # =========================================================================
    # 5. DEFINITIONAL INDIVIDUALS (NEEDED BY VALUE & NOMINAL DEFINITIONS)
    # =========================================================================
    g.add((MO.Spain, RDF.type, OWL.NamedIndividual))
    g.add((MO.Spain, RDF.type, MO.Country))
    g.add((MO.Spain, RDFS.label, Literal("Spain", lang="en")))
    g.add((MO.Spain, MO.placeName, Literal("Spain", datatype=XSD.string)))

    grammy_defs = [
        ("GrammyAwardAlbumOfTheYear", "Grammy Award for Album of the Year"),
        ("GrammyAwardRecordOfTheYear", "Grammy Award for Record of the Year"),
        ("GrammyAwardSongOfTheYear", "Grammy Award for Song of the Year"),
        ("GrammyAwardBestPopVocalAlbum", "Grammy Award for Best Pop Vocal Album"),
        ("GrammyAwardBestRapAlbum", "Grammy Award for Best Rap Album"),
        ("GrammyAwardBestRapSong", "Grammy Award for Best Rap Song"),
        ("GrammyAwardBestDanceElectronicAlbum", "Grammy Award for Best Dance/Electronic Album"),
        ("GrammyAwardBestLatinRockOrAlternativeAlbum", "Grammy Award for Best Latin Rock or Alternative Album"),
        ("GrammyHallOfFame", "Grammy Hall of Fame"),
        ("GrammyLegendAward", "Grammy Legend Award"),
        ("LatinGrammyAlbumOfTheYear", "Latin Grammy Award for Album of the Year"),
    ]
    grammy_uris = []
    for gid, gname in grammy_defs:
        gu = MO[gid]
        g.add((gu, RDF.type, OWL.NamedIndividual))
        g.add((gu, RDF.type, MO.Award))
        g.add((gu, RDFS.label, Literal(gname, lang="en")))
        g.add((gu, MO.awardName, Literal(gname, datatype=XSD.string)))
        grammy_uris.append(gu)

    # =========================================================================
    # 6. DEFINED CLASSES (16 CLASSES ACROSS 8 DISTINCT OWL 2 CONSTRUCTS)
    # =========================================================================
    def create_some_restriction(prop_uri, filler_uri):
        r = BNode()
        g.add((r, RDF.type, OWL.Restriction))
        g.add((r, OWL.onProperty, prop_uri))
        g.add((r, OWL.someValuesFrom, filler_uri))
        return r

    def create_only_restriction(prop_uri, filler_uri):
        r = BNode()
        g.add((r, RDF.type, OWL.Restriction))
        g.add((r, OWL.onProperty, prop_uri))
        g.add((r, OWL.allValuesFrom, filler_uri))
        return r

    def create_value_restriction(prop_uri, value_node):
        r = BNode()
        g.add((r, RDF.type, OWL.Restriction))
        g.add((r, OWL.onProperty, prop_uri))
        g.add((r, OWL.hasValue, value_node))
        return r

    def create_min_card_restriction(prop_uri, min_card, on_class_uri=None):
        r = BNode()
        g.add((r, RDF.type, OWL.Restriction))
        g.add((r, OWL.onProperty, prop_uri))
        if on_class_uri:
            g.add((r, OWL.minQualifiedCardinality, Literal(min_card, datatype=XSD.nonNegativeInteger)))
            g.add((r, OWL.onClass, on_class_uri))
        else:
            g.add((r, OWL.minCardinality, Literal(min_card, datatype=XSD.nonNegativeInteger)))
        return r

    def create_max_card_restriction(prop_uri, max_card, on_class_uri=None):
        r = BNode()
        g.add((r, RDF.type, OWL.Restriction))
        g.add((r, OWL.onProperty, prop_uri))
        if on_class_uri:
            g.add((r, OWL.maxQualifiedCardinality, Literal(max_card, datatype=XSD.nonNegativeInteger)))
            g.add((r, OWL.onClass, on_class_uri))
        else:
            g.add((r, OWL.maxCardinality, Literal(max_card, datatype=XSD.nonNegativeInteger)))
        return r

    def create_data_range_min_restriction(prop_uri, xsd_type, min_inclusive_val):
        dt_bnode = BNode()
        g.add((dt_bnode, RDF.type, RDFS.Datatype))
        g.add((dt_bnode, OWL.onDatatype, xsd_type))
        facet_bnode = BNode()
        g.add((facet_bnode, XSD.minInclusive, Literal(min_inclusive_val, datatype=xsd_type)))
        c = Collection(g, None, [facet_bnode])
        g.add((dt_bnode, OWL.withRestrictions, c.uri))
        r = BNode()
        g.add((r, RDF.type, OWL.Restriction))
        g.add((r, OWL.onProperty, prop_uri))
        g.add((r, OWL.someValuesFrom, dt_bnode))
        return r

    def add_defined_class(class_uri, superclass_uri, definition_bnode_or_list, label, comment):
        g.add((class_uri, RDF.type, OWL.Class))
        g.add((class_uri, RDFS.label, Literal(label, lang="en")))
        g.add((class_uri, RDFS.comment, Literal(comment, lang="en")))
        g.add((class_uri, RDFS.subClassOf, superclass_uri))
        if isinstance(definition_bnode_or_list, list):
            inter_bnode = BNode()
            g.add((inter_bnode, RDF.type, OWL.Class))
            elements = [superclass_uri] + definition_bnode_or_list
            c = Collection(g, None, elements)
            g.add((inter_bnode, OWL.intersectionOf, c.uri))
            g.add((class_uri, OWL.equivalentClass, inter_bnode))
        else:
            g.add((class_uri, OWL.equivalentClass, definition_bnode_or_list))

    # 1. Cardinality Restrictions
    add_defined_class(MO.MusicGroup, MO.Organization, [create_min_card_restriction(MO.hasMember, 2, MO.SoloArtist)],
                      "MusicGroup", "An organization representing a musical band composed of 2 or more solo artists.")
    add_defined_class(MO.Album, MO.Release, [create_min_card_restriction(MO.hasTrack, 7, MO.Track)],
                      "Album", "A full-length music release packaging at least 7 audio tracks.")
    add_defined_class(MO.EP, MO.Release, [create_min_card_restriction(MO.hasTrack, 4, MO.Track), create_max_card_restriction(MO.hasTrack, 6, MO.Track)],
                      "EP", "An Extended Play release packaging between 4 and 6 audio tracks.")
    add_defined_class(MO.Single, MO.Release, [create_max_card_restriction(MO.hasTrack, 3, MO.Track)],
                      "Single", "A commercial or promotional release packaging at most 3 audio tracks.")
    add_defined_class(MO.CollaborativeTrack, MO.Track, [create_min_card_restriction(MO.performedBy, 2, MO.Agent)],
                      "CollaborativeTrack", "An audio track performed jointly by two or more artists.")

    # 2. Value Restriction
    add_defined_class(MO.ExplicitTrack, MO.Track, [create_value_restriction(MO.isExplicit, Literal(True, datatype=XSD.boolean))],
                      "ExplicitTrack", "An individual audio track carrying explicit lyrics advisory content.")

    # 3. Data Range Restrictions
    add_defined_class(MO.LongTrack, MO.Track, [create_data_range_min_restriction(MO.durationSeconds, XSD.integer, 300)],
                      "LongTrack", "An audio track with a duration of 300 seconds (5 minutes) or longer.")
    add_defined_class(MO.FastTrack, MO.Track, [create_data_range_min_restriction(MO.tempoBPM, XSD.integer, 120)],
                      "FastTrack", "An up-tempo musical track with 120 or more beats per minute.")
    add_defined_class(MO.MegaVenue, MO.Venue, [create_data_range_min_restriction(MO.maximumCapacity, XSD.integer, 50000)],
                      "MegaVenue", "A major stadium or festival arena with spectator capacity of at least 50,000.")

    # 4. Existential Restrictions
    add_defined_class(MO.SampledTrack, MO.Track, [create_some_restriction(MO.samples, MO.Track)],
                      "SampledTrack", "A musical track that samples elements of an earlier recorded audio work.")
    add_defined_class(MO.CoverTrack, MO.Track, [create_some_restriction(MO.isCoverOf, MO.Track)],
                      "CoverTrack", "A musical track recorded as a cover version of an existing song.")
    add_defined_class(MO.AwardWinningArtist, MO.Agent, [create_some_restriction(MO.awardedWith, MO.Award)],
                      "AwardWinningArtist", "An artist who has been conferred at least one recognized music industry distinction.")

    # 5. Nested Expression
    add_defined_class(MO.TouringPerformance, MO.LivePerformance, [create_some_restriction(MO.belongsToTour, MO.Tour)],
                      "TouringPerformance", "A live concert date that forms part of an organized international concert tour.")

    # 6. Nested Expression + Value Restriction
    city_in_spain = BNode()
    g.add((city_in_spain, RDF.type, OWL.Class))
    c_city_spain = Collection(g, None, [MO.City, create_value_restriction(MO.locatedIn, MO.Spain)])
    g.add((city_in_spain, OWL.intersectionOf, c_city_spain.uri))
    add_defined_class(MO.SpanishVenue, MO.Venue, [create_some_restriction(MO.locatedIn, city_in_spain)],
                      "SpanishVenue", "A performance venue situated in a city located within Spain.")

    # 7. Nominals / Enumeration (owl:oneOf)
    grammy_enum = BNode()
    g.add((grammy_enum, RDF.type, OWL.Class))
    c_grammy = Collection(g, None, grammy_uris)
    g.add((grammy_enum, OWL.oneOf, c_grammy.uri))
    add_defined_class(MO.GrammyAward, MO.Award, grammy_enum,
                      "GrammyAward", "An official Grammy Award distinction awarded by the Recording Academy.")

    # 8. Universal + Complement (CleanRelease)
    not_explicit = BNode()
    g.add((not_explicit, RDF.type, OWL.Class))
    g.add((not_explicit, OWL.complementOf, MO.ExplicitTrack))
    add_defined_class(MO.CleanRelease, MO.Release, [create_only_restriction(MO.hasTrack, not_explicit)],
                      "CleanRelease", "A musical release where all constituent audio tracks are clean / non-explicit.")

    g.serialize(destination=output_path, format="xml")
    print(f"[+] Created OWL 2 schema ({len(g)} triples) -> {output_path}")
    return output_path


if __name__ == "__main__":
    create_schema()
