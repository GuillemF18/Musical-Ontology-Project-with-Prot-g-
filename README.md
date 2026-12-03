# Music Industry & Live Entertainment Analytics Ontology (OWL 2 DL)

**Course:** Knowledge Representation · Bachelor's Degree in Artificial Intelligence · UAB · 2026–27  
**Authors:** Marc Font Hostalet (`NIU: 1791942`) & Guillem Fernández Romans (`NIU: 1794663`)  
**Standard:** W3C OWL 2 DL (RDF/XML) · Validated with RDFLib, Owlready2 & Protégé 5.6+

---

## 1. Project Structure

```text
.
├── README.md                  # Single project & query guide (this file)
├── report.pdf                 # Final academic report (design, metrics, reasoning, CQs, AI reflection)
├── ontology/
│   ├── music_schema.owl       # OWL 2 DL schema (TBox + definitional individuals, RDF/XML)
│   └── music_ontology.owl     # Populated OWL 2 ontology (schema + dataset, RDF/XML)
├── data/
│   ├── artists.csv            # Solo artists, music groups, record labels, memberships, genres, awards
│   ├── releases.csv           # Albums, EPs, singles, dates, UPCs, track counts, closure flags
│   ├── tracks.csv             # Audio tracks, durations, BPMs, ISRCs, explicit flags, lyrics, sampling/covers
│   ├── events.csv             # Tours, live performances, festivals, dates, prices, venues
│   ├── places.csv             # Countries, cities, venues, capacities, containment
│   └── awards_genres.csv      # Industry awards and musical genres
├── scripts/
│   ├── create_schema.py       # Builds ontology/music_schema.owl in RDF/XML
│   ├── populate_ontology.py   # Owlready2 script: loads schema, reads data/*.csv, saves music_ontology.owl
│   ├── generate_report.py     # Generates report.pdf directly from ontology metrics and diagrams
│   └── run_all.py             # End-to-end runner (schema -> populate -> CQ3-CQ6 tests)
└── queries/
    ├── cq1.txt                # Competency Question 1 (DL Query - Manchester syntax)
    ├── cq2.txt                # Competency Question 2 (DL Query - Manchester syntax)
    ├── cq3.sparql             # Competency Question 3 (SPARQL aggregation query)
    ├── cq4.sparql             # Competency Question 4 (SPARQL multi-hop traversal query)
    ├── cq5.py                 # Competency Question 5 (Python + Owlready2 explicit track analytics)
    ├── cq6.py                 # Competency Question 6 (Python + Owlready2 Spanish tour capacity)
    └── run_sparql.py          # Executes cq3.sparql and cq4.sparql over ontology/music_ontology.owl
```

---

## 2. Dataset Metadata & Selection Summary

* **Dataset Title:** Music Knowledge Representation Multi-Source Dataset (Curated Cross-Genre Music Corpus)
* **Publishers & Open Data Repositories:**
  * **Wikidata (Linked Open Data)** — Wikimedia Foundation (`https://query.wikidata.org/`)
  * **Deezer Public Music API** — Deezer SA (`https://api.deezer.com/`)
  * **MusicBrainz Open Music Encyclopedia** — MetaBrainz Foundation (`https://musicbrainz.org/`)
* **Download / Harvest Date:** October 22, 2026 (verified and normalized into `data/*.csv` on December 3, 2026).
* **Loaded Fragment vs. Total:** Across the full discographies of the 9 selected artists, the source pool exceeds ~4,800 tracks and ~350 releases. Our curated CSV fragment in `data/` loads **100% of its 233 records** (**54 tracks**, **29 releases**, **63 agents**, **22 music events**, **21 places**, **27 genres**, **17 awards**), including complete tracklists for *Thriller* (9 tracks) and *Kaleidoscope EP* (5 tracks) plus 11 singles so cardinality and `only` closure inferences trigger cleanly.

---

## 3. Competency Questions (`queries/cq1`–`cq6`)

| ID | File | Formalism | How to Run | Expected Answer |
| :--- | :--- | :--- | :--- | :--- |
| **CQ1** | `queries/cq1.txt` | **DL Query** (Protégé, HermiT ON) | Open `ontology/music_ontology.owl` in Protégé, start **HermiT**, open **DL Query**, paste query, check **Instances**. | **3 inferred tracks** (`tempoBPM >= 120` and `durationSeconds >= 300`): `LoseYourself` (326s, 171 BPM), `OneMoreTime` (320s, 123 BPM), `WannaBeStartinSomethin` (363s, 122 BPM). |
| **CQ2** | `queries/cq2.txt` | **DL Query** (Protégé, HermiT ON) | Open `ontology/music_ontology.owl` in Protégé, start **HermiT**, open **DL Query**, paste query, check **Instances**. | **4 inferred concerts** (part of a `Tour` at a `Venue` with `maximumCapacity >= 50000`): `QueenLiveAtWembley1986`, `MichaelJacksonBadWembley1988`, `ColdplayBarcelona2023`, `TaylorSwiftErasTourMadrid2024`. |
| **CQ3** | `queries/cq3.sparql` | **SPARQL** (`rdflib` / Protégé) | Run `python queries/run_sparql.py` from project root (or paste into Protégé SPARQL tab). | **6 multi-album artists** (`>= 2` asserted albums): `Daft Punk` (2 albums, 4 tracks, 313s avg), `Eminem` (2, 4, 330s), `Queen` (2, 4, 219s), `Coldplay` (2, 3, 276s), `Rosalía` (2, 3, 160s), `Taylor Swift` (2, 3, 217s). |
| **CQ4** | `queries/cq4.sparql` | **SPARQL** (`rdflib` / Protégé) | Run `python queries/run_sparql.py` from project root (or paste into Protégé SPARQL tab). | **5 track rows** composed by members of bands signed to `EMIRecords`, ordered by BPM: `We Are the Champions` (64), `Bohemian Rhapsody` [Album & Single] (72), `Love of My Life` (78), `We Will Rock You` (81). |
| **CQ5** | `queries/cq5.py` | **Python + Owlready2** | Run `python queries/cq5.py` from project root. | Explicit ratios across 54 tracks: `Eminem` 100.0% (5/5), `Bad Bunny` 66.7% (2/3), `Dido` 50.0% (1/2), `Rosalía` 20.0% (1/5); 13 artists with 100% clean catalogs (0.0%). |
| **CQ6** | `queries/cq6.py` | **Python + Owlready2** | Run `python queries/cq6.py` from project root. | **4 Spanish venues & concerts** (`Santiago Bernabéu Stadium` 81,044; `Parc del Fòrum` 65,000; `Estadi Olímpic Lluís Companys` 55,926; `Palau Sant Jordi` 17,960). Total aggregate capacity: **219,930 attendees**. |

---

## 4. Quick Start & Empty-Folder Verification

Requirements: Python 3.10+ with `owlready2` and `rdflib` (`reportlab` and `matplotlib` only if regenerating `report.pdf`).

```bash
# 1. Build schema (ontology/music_schema.owl)
python scripts/create_schema.py

# 2. Populate ontology from data/*.csv using Owlready2 (ontology/music_ontology.owl)
python scripts/populate_ontology.py

# 3. Execute SPARQL and Owlready2 competency questions
python queries/run_sparql.py
python queries/cq5.py
python queries/cq6.py

# Or run the entire pipeline in one command:
python scripts/run_all.py
```

To inspect reasoning in **Protégé 5.6+**: open `ontology/music_ontology.owl`, select **Reasoner -> HermiT -> Start reasoner**, inspect the **Inferred Class Hierarchy**, and execute `queries/cq1.txt` and `queries/cq2.txt` in the **DL Query** tab.
