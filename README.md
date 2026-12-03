# Music Information Representation & Live Entertainment Analytics Ontology

[![W3C OWL 2](https://img.shields.io/badge/W3C-OWL%202%20DL-blue.svg)](https://www.w3.org/TR/owl2-overview/)
[![Protégé 5.6+](https://img.shields.io/badge/Protégé-5.6.9%20Tested-purple.svg)](https://protege.stanford.edu/)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%20%7C%20rdflib%20%7C%20owlready2-green.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A formal **OWL 2 DL Ontology** for knowledge representation, semantic search, and live event reasoning across musical agents, recorded works, live concerts, venues, genres, and industry distinctions.

Built for the **Knowledge Representation (KR)** course at **Universitat Autònoma de Barcelona (UAB)** by:
* **Marc Font Hostalet** (NIU: 1791942)
* **Guillem Fernández Romans** (NIU: 1794663)

Strictly aligned with the **Recap Session Guidelines** (*What the Ontology Engineering project requires and what to watch out for*, Nov 2026).

---

## 1. Project Overview & Features

* **Complete Formal Taxonomy:** 6 mutually disjoint top-level branches (`Agent`, `MusicalWork`, `MusicEvent`, `Place`, `Genre`, `Award`) with 3+ depth levels.
* **16 Defined Classes Across 8 Logical Constructs:** Cardinality (`min`, `max`, `range`), Value (`hasValue`), Data range (`[>=]`), Existential (`some`), Universal (`only`), Complement (`not`), Nominals (`oneOf`), and Nested expressions.
* **Full Coverage & Disjointness Axioms:** `owl:AllDisjointClasses` on top roots, plus `owl:disjointUnionOf` coverage axioms partitioning `Agent` into `SoloArtist ⊔ Organization` and `Release` into `Album ⊔ EP ⊔ Single`.
* **Logical Object Properties:** Inverses (8 pairs), **Symmetric** (`collaboratesWith`), and **Transitive** (`locatedIn`: Venue $\to$ City $\to$ Country). 100% domain and range coverage.
* **Rich Data Attributes:** 19 functional data properties (ISRC, UPC, tempo BPM, duration, explicit lyrics, capacity, dates, etc.) with 100% domain and range coverage.
* **Unique Name Assumption Support (`AllDifferent`):** `owl:AllDifferent` asserted across countable entity sets (tracks, artists, venues, releases) enabling Open World cardinality classification in reasoners.
* **100% Consistent & Satisfiable:** Zero unsatisfiable classes under `owl:Nothing` in Protégé HermiT reasoner.

---

## 2. Repository Structure & Empty-Folder Test Files

| File | Description |
| :--- | :--- |
| **[`music_ontology.owl`](music_ontology.owl)** | The core OWL 2 ontology file in RDF/XML syntax (2,618 RDF triples, 196 named individuals, 16 defined classes). |
| **[`music_ontology.ttl`](music_ontology.ttl)** | Turtle syntax serialization of the entire knowledge base for easy human inspection. |
| **[`class_hierarchy.txt`](class_hierarchy.txt)** | Clean text visualization of the IS-A taxonomy and defined classes matrix. |
| **[`Ontology_Engineering_Assignment_Music.md`](Ontology_Engineering_Assignment_Music.md)** | Full academic report detailing the 7-step methodology, 6 formal CQs, 25+ SPARQL catalog, and Recap Session checklist. |
| **[`test_sparql_cqs.py`](test_sparql_cqs.py)** | Automated test runner executing SPARQL CQs (including official CQ 3 and CQ 4). |
| **[`test_owlready2_cqs.py`](test_owlready2_cqs.py)** | Python with Owlready2 runner executing official CQ 5 and CQ 6 with reasoner synchronization. |
| **[`build_ontology.py`](build_ontology.py)** | Automated pipeline harvesting live web databases and building the OWL 2 knowledge base. |
| **[`artists_config.json`](artists_config.json)** | JSON configuration listing populated artists. |
| **[`web_cache.json`](web_cache.json)** | Offline cache for deterministic, offline-resilient execution. |
| **[`Entrega 1/`](Entrega%201)** | Initial domain declaration PDF and first-draft OWL class hierarchy. |

---

## 3. The Six Official Competency Questions (Slides 2, 22-26)

The project formalizes **six complex questions across three distinct formalisms**, each chosen for its specific semantic strength:

### 1. DL Query 1 (Protégé Reasoner ON)
* **Question:** Which audio tracks are classified as extended high-tempo dance tracks (tempo $\ge 120$ BPM and duration $\ge 300$ seconds)?
* **Expression:** `Track and (tempoBPM some xsd:integer[>= 120]) and (durationSeconds some xsd:integer[>= 300])` (or `FastTrack and LongTrack`).
* **Expected Inferred Result:** `mo:LoseYourself`, `mo:OneMoreTime`.

### 2. DL Query 2 (Protégé Reasoner ON)
* **Question:** Which live concert dates belong to an international tour and are hosted in mega-capacity stadium venues ($\ge 50,000$ spectators)?
* **Expression:** `LivePerformance and (belongsToTour some Tour) and (heldAt some (Venue and (maximumCapacity some xsd:integer[>= 50000])))`.
* **Expected Inferred Result:** `mo:ColdplayBarcelona2023`, `mo:QueenLiveAtWembley1986`, `mo:TaylorSwiftMadrid2024`.

### 3. SPARQL Query 1 (`test_sparql_cqs.py`)
* **Question:** Which artists have released multiple albums, how many total tracks do they package across those albums, and what is their average track duration in seconds?
* **Command:** `python test_sparql_cqs.py`
* **Expected Result:** Queen (2 albums, 4 tracks, 219s avg), Daft Punk (2 albums, 4 tracks, 313s avg), Eminem (2 albums, 4 tracks, 330s avg), Taylor Swift (2 albums, 3 tracks, 217s avg), Coldplay (2 albums, 3 tracks, 276s avg), Rosalía (2 albums, 3 tracks, 160s avg).

### 4. SPARQL Query 2 (`test_sparql_cqs.py`)
* **Question:** Which musical tracks were composed by an artist who is an official band member signed to EMI Records, and what are their parent releases and tempos in BPM?
* **Command:** `python test_sparql_cqs.py`
* **Expected Result:** Tracks by Freddie Mercury & Brian May (*We Are the Champions*, *Bohemian Rhapsody*, *Love of My Life*, *We Will Rock You*).

### 5. Python with Owlready2 Query 1 (`test_owlready2_cqs.py`)
* **Question:** Synchronize the reasoner, evaluate inferred instances of `ExplicitTrack`, and compute the exact proportion and percentage of explicit tracks per artist.
* **Command:** `python test_owlready2_cqs.py`
* **Expected Result:** Eminem: 5/5 (100.0%), Bad Bunny: 2/3 (66.7%), Rosalía: 1/5 (20.0%), Clean Artists (0.0%): Taylor Swift, Coldplay, Dua Lipa, Queen, Daft Punk, Michael Jackson.

### 6. Python with Owlready2 Query 2 (`test_owlready2_cqs.py`)
* **Question:** Synchronize the reasoner, evaluate geographic containment for venues in Spain (`SpanishVenue`), and compute the cumulative seating capacity for all tour dates hosted across Spain.
* **Command:** `python test_owlready2_cqs.py`
* **Expected Result:** 4 concert dates across 4 venues (Palau Sant Jordi, Estadi Olímpic, Parc del Fòrum, Santiago Bernabéu), total capacity: **219,930 attendees**.

---

## 4. How to Run & Verify (The Empty-Folder Test)

To verify that the deliverable passes the **Empty-Folder Test** (Slide 27-28 of Recap Session):

1. **Run SPARQL Competency Questions:**
   ```bash
   python test_sparql_cqs.py
   ```
2. **Run Python with Owlready2 Competency Questions:**
   ```bash
   python test_owlready2_cqs.py
   ```
3. **Rebuild or Expand Knowledge Base:**
   ```bash
   python build_ontology.py
   ```
4. **Protégé 5.6+ Verification:**
   * Open `music_ontology.owl`.
   * Start Reasoner $\to$ **HermiT**.
   * Verify **Inferred Class Hierarchy** and paste DL queries into the **DL Query** tab.

---

## 5. Class Hierarchy (IS-A Taxonomy)

```text
owl:Thing
│
├── Agent
│   ├── SoloArtist
│   └── Organization
│       ├── MusicGroup
│       └── RecordLabel
│
├── MusicalWork
│   ├── Release
│   │   ├── Album
│   │   ├── EP
│   │   └── Single
│   └── Track
│
├── MusicEvent
│   ├── LivePerformance
│   ├── Tour
│   └── Festival
│
├── Place
│   ├── Venue
│   └── Location
│       ├── Country
│       └── City
│
├── Genre
│
└── Award
```

---

## 6. How to Inspect in Protégé 5.6+

1. Download and launch **Protégé 5.6.x** ([protege.stanford.edu](https://protege.stanford.edu/)).
2. Select **File $\to$ Open...** and choose [`music_ontology.owl`](music_ontology.owl).
3. **Entities Tab:**
   * Explore the **Classes** tree (`Agent`, `MusicalWork`, `MusicEvent`, `Place`, `Genre`, `Award`).
   * Explore **Object Properties** (`collaboratesWith`, `locatedIn`, `isMemberOf`, `isPartOf`, `samples`, `isCoverOf`).
   * Explore **Data Properties** (`tempoBPM`, `durationSeconds`, `isrcCode`, `upcCode`, `realName`, `maximumCapacity`).
   * Inspect **Individuals by Class** to browse artists, albums, tracks, venues, and tours.
4. **Reasoning:**
   * Select **Reasoner $\to$ HermiT** (or **Pellet**).
   * Click **Reasoner $\to$ Start Reasoner**.
   * Protégé will verify consistency with zero errors and infer inverse/transitive relationships.

---

## 7. Dynamic Knowledge Pipeline: Adding & Removing Artists

You can dynamically populate the ontology for any artist by executing `build_ontology.py`. The script will query open web databases (**Deezer API** and **Wikidata**) live and rebuild the knowledge graph:

### Add an artist dynamically from the internet
```bash
python build_ontology.py --add "Lady Gaga"
```
*Automatically queries Deezer for albums, tracks, ISRCs, UPCs, and Wikidata for real name, birth date, Instagram, and adds her to the OWL ontology.*

### Remove an artist
```bash
python build_ontology.py --remove "Coldplay"
```

### Build with a specific custom artist list
```bash
python build_ontology.py --artists "Queen" "Rosalía" "Daft Punk" "Taylor Swift"
```

---

## 8. Open Data Repositories Integrated

* **Wikidata SPARQL / EntityData:** [https://query.wikidata.org/](https://query.wikidata.org/)
* **Deezer Public Music API:** [https://api.deezer.com/](https://api.deezer.com/)
* **MusicBrainz Open Knowledge Base:** [https://musicbrainz.org/](https://musicbrainz.org/)
