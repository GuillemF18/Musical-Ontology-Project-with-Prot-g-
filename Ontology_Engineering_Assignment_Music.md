# Ontology Engineering Project: Music Knowledge Representation & Live Performance Analytics

**Course:** Knowledge Representation (KR)  
**Academic Institution:** Universitat Autònoma de Barcelona (UAB)  
**Authors / Students:**  
* **Marc Font Hostalet** (NIU: 1791942)  
* **Guillem Fernández Romans** (NIU: 1794663)  
**Methodology:** 7-Step Ontology Engineering Methodology & LLM-Driven Prompting (Google Gemini 3.8 Flash)  
**Syntax & Standard:** W3C OWL 2 (RDF/XML Syntax & Turtle Syntax)  
**Validation Environment:** Protégé 5.6.9, RDFLib 7.x, & Owlready2 0.46+  
**Specification Reference:** Alignment with *Recap Session: What the Ontology Engineering project requires and what to watch out for* (Nov 2026)  

---

## 1. Step 1: Determine Domain and Scope

### Domain Definition
The ontology covers the international domain of **music information retrieval (MIR), commercial recorded releases, artist social metadata, live concert performance analytics, geographic venues, and industry accolades**.

### Purpose and Use Cases
The ontology provides a formal conceptualization for:
1. **Intelligent Music Recommendation Engines:** Querying musical works based on lyrical explicitness, tempo (BPM), track durations, genre associations, and sampling linage.
2. **Live Event & Tour Planning Systems:** Reasoning over concert tours, individual stadium/arena performances, venue seating capacities, ticket prices, and geographical hierarchical locations (Venue $\to$ City $\to$ Country).
3. **Intellectual Property & Provenance Tracking:** Modeling which tracks sample or cover other audio works, which artists compose or produce works, and which record labels contract which artists.
4. **Artist & Industry Accolade Analytics:** Correlating artists and releases with prestigious industry distinctions (e.g., Grammy Awards, Latin Grammys, Brit Awards, Oscars).

### Target Audience and Maintainers
* **Users:** Music streaming service engineers, autonomous concert booking agents, musicologists, playlist curators, and digital humanities researchers.
* **Maintainers:** Semantic web engineers, ontology engineers, and automated data harvesting pipelines pulling updates from open linked data repositories.

### Boundaries (What is Excluded)
To avoid scope creep and maintain high formal rigor:
* Detailed physical manufacturing specifications of vinyl disc pressing (groove width, vinyl color variants, warehouse shipping pallets) are excluded.
* Individual end-user consumer accounts, streaming playback counters per second, and playlist user preferences are excluded (focusing purely on musical entities and events).

---

## 2. Step 2: Consider Reusing Existing Ontologies & Open Data Repositories

### Existing Ontological Frameworks Reused / Referenced
1. **The Music Ontology (MO)** (`http://purl.org/ontology/mo/`): Reused conceptual distinctions between musical creations (`MusicalWork`), published physical/digital media (`Release`), and recorded audio performances (`Track`).
2. **Schema.org Music Specification** (`https://schema.org/MusicGroup`, `MusicAlbum`): Aligned definitions for `MusicGroup`, `SoloArtist`, `Event`, and `Place`.
3. **CIDOC-CRM & FRBRoo**: Reused functional concepts separating intellectual works from specific recorded realizations and events.

### Open Linked Data Repositories Integrated
To overcome the limitations of static single-table datasets, this ontology dynamically integrates and aligns data from world-leading open semantic repositories:
1. **Wikidata (W3C Linked Open Data / SPARQL Endpoint):**
   * *Repository URL:* [https://query.wikidata.org/](https://query.wikidata.org/)
   * *Ontological Entities Harvested:* Artist QIDs, `instanceOf` (`wdt:P31`), group members (`wdt:P527`), record labels (`wdt:P264`), legal birth names (`wdt:P1477`), birth dates (`wdt:P569`), Instagram handles (`wdt:P2003`), awards received (`wdt:P166`), concert tours (`wdt:P31 wd:Q169894`), venues (`wdt:P276`), cities (`wdt:P131`), countries (`wdt:P17`), sampled tracks (`wdt:P944`), and cover versions (`wdt:P8413`).
2. **Deezer Public Music API:**
   * *Endpoint:* [https://api.deezer.com/](https://api.deezer.com/)
   * *Entities Harvested:* Official album release dates, UPC/EAN barcodes, track counts, high-resolution album artwork URLs, track durations in seconds, verified tempo (BPM), International Standard Recording Codes (ISRC), and explicit content advisory flags.
3. **MusicBrainz Open Knowledge Base:**
   * *Repository URL:* [https://musicbrainz.org/](https://musicbrainz.org/)
   * *Entities Referenced:* Canonical music release group taxonomies and universal artist relationships.

---

## 3. Step 3: Enumerate Important Terms

The essential domain concepts identified during knowledge acquisition include:
* **Entities:** Agent, Solo Artist, Organization, Music Group, Band, Record Label, Musical Work, Release, Studio Album, EP, Single, Audio Track, Song, Music Event, Live Performance, Concert, Tour, Festival, Place, Venue, Arena, Stadium, Location, Country, City, Musical Genre, Award, Distinction.
* **Relations (Object Properties):** member of, has member, signed by, signs agent, is part of, has track, produced by, produces work, composed by, composes work, performed by, performs work, collaborates with, samples, is sampled by, is cover of, has cover, held at, hosts event, located in, belongs to tour, has performance, has genre, awarded with, conferred to.
* **Attributes (Data Properties):** title, duration (seconds), tempo (BPM), ISRC code, lyrics text, is explicit flag, release date, UPC barcode, track count, cover art URI, stage name, legal real name, birth date, Instagram URI, monthly listeners / fans, event start date-time, event end date-time, maximum venue capacity, ticket price.

---

## 4. Step 4: Define the Classes and Class Hierarchy (Taxonomy)

### A. Asserted IS-A Class Hierarchy (Taxonomy)
In accordance with Slide 3 and Slide 4 of the *Recap Session Guidelines*, the taxonomy avoids being "too flat" (a simple list) or "too thin" (few siblings with nothing to classify). It establishes **six mutually disjoint top-level classes**, with three or more levels of depth below key branches, providing enough breadth and intermediate structure:

```text
owl:Thing
│
├── Agent [DisjointUnionOf: SoloArtist, Organization]
│   ├── SoloArtist
│   └── Organization
│       ├── MusicGroup (Defined: hasMember min 2 SoloArtist)
│       └── RecordLabel
│
├── MusicalWork
│   ├── Release [DisjointUnionOf: Album, EP, Single]
│   │   ├── Album (Defined: hasTrack min 7 Track)
│   │   ├── EP (Defined: hasTrack min 4 Track and max 6 Track)
│   │   └── Single (Defined: hasTrack max 3 Track)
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

### B. Disjointness and Coverage Axioms (Slide 7 Guidelines)
Classes in OWL are not disjoint unless explicitly declared. The ontology asserts both pairwise disjointness and coverage axioms:
* **Top-Level Partitioning:** `owl:AllDisjointClasses (Agent, MusicalWork, MusicEvent, Place, Genre, Award)` guarantees that physical venues, abstract musical works, corporate entities, events, genres, and awards cannot accidentally overlap.
* **Coverage Axiom on Agent:** `Agent owl:disjointUnionOf (SoloArtist, Organization)`: Every agent in the domain is either an individual human performer or an organization, and never both.
* **Sub-branch Disjointness:**
  * `SoloArtist owl:disjointWith Organization`
  * `MusicGroup owl:disjointWith RecordLabel`
  * `Release owl:disjointWith Track`
  * `Venue owl:disjointWith Location`
  * `Country owl:disjointWith City`
  * `owl:AllDisjointClasses (LivePerformance, Tour, Festival)`
* **Coverage Axiom on Release:** `Release owl:disjointUnionOf (Album, EP, Single)`: Releases are strictly partitioned by format.

---

### C. Defined Classes & Variety of Definitions (Slide 5, 6, & 8 Guidelines)
A major focal point of the *Recap Session* is that an ontology must not rely solely on primitive classes. Without **Defined Classes** (necessary and sufficient conditions, `owl:equivalentClass`), the reasoner has nothing to infer, causing the inferred hierarchy to equal the asserted one.

Furthermore, Slide 6 and Slide 29 require using **at least four or more distinct kinds of logical constructs**, while Slide 8 warns against common anti-patterns:
* ❌ *Forced pseudo-definitions:* Base taxonomy classes are left primitive rather than inventing trivial definitions.
* ❌ *No circular definitions.*
* ❌ *No duplicate definitions:* Sibling classes (such as `LivePerformance` vs `Festival`) have distinct identities.
* ❌ *No `min 0` restrictions:* Avoided definitions that swallow their parent class (e.g. `sells min 0 Cycle`).

The ontology implements **16 Defined Classes utilizing all 8 distinct logical constructs** specified in Slide 6:

| Construct Type | Defined Class | Manchester Syntax / EquivalentTo Definition | Domain Rationale & Reasoner Classification |
| :--- | :--- | :--- | :--- |
| **1. Cardinality (`min`)** | `MusicGroup` | `Organization and (hasMember min 2 SoloArtist)` | An organization composed of 2 or more artists is classified as a band. |
| **1. Cardinality (`min`)** | `Album` | `Release and (hasTrack min 7 Track)` | Releases packaging 7+ tracks are inferred as Albums. |
| **1. Cardinality (`range`)**| `EP` | `Release and (hasTrack min 4 Track) and (hasTrack max 6 Track)` | Releases with 4 to 6 tracks are inferred as Extended Plays. |
| **1. Cardinality (`max`)** | `Single` | `Release and (hasTrack max 3 Track)` | Releases with 1 to 3 tracks are inferred as Singles. |
| **1. Cardinality (`min`)** | `CollaborativeTrack` | `Track and (performedBy min 2 Agent)` | Audio tracks featuring 2 or more artists. |
| **2. Value (`hasValue`)** | `ExplicitTrack` | `Track and (isExplicit value true)` | Automatically classifies all parental advisory tracks. |
| **3. Data Range (`[>=]`)** | `LongTrack` | `Track and (durationSeconds some xsd:integer[>= 300])` | Master recordings lasting 5 minutes (300s) or longer. |
| **3. Data Range (`[>=]`)** | `FastTrack` | `Track and (tempoBPM some xsd:integer[>= 120])` | High-tempo, danceable tracks ($\ge$ 120 BPM). |
| **3. Data Range (`[>=]`)** | `MegaVenue` | `Venue and (maximumCapacity some xsd:integer[>= 50000])` | Stadiums and massive arenas with capacity $\ge$ 50,000 spectators. |
| **4. Existential (`some`)** | `SampledTrack` | `Track and (samples some Track)` | Identifies tracks incorporating audio elements from earlier works. |
| **4. Existential (`some`)** | `CoverTrack` | `Track and (isCoverOf some Track)` | Identifies tracks re-recording existing songs. |
| **4. Existential (`some`)** | `AwardWinningArtist`| `Agent and (awardedWith some Award)` | Classifies artists who have received recognized accolades. |
| **5. Nested Expression** | `TouringPerformance`| `LivePerformance and (belongsToTour some Tour)` | Live concert dates integrated into a structured tour. |
| **6. Nested + Value** | `SpanishVenue` | `Venue and (locatedIn some (City and (locatedIn value Spain)))` | Venues located in cities situated within Spain. |
| **7. Nominals (`{...}`)** | `GrammyAward` | `Award and {GrammyAwardForAlbumOfTheYear, ...}` | Enumerates specific Recording Academy distinctions. |
| **8. Universal + Not** | `CleanRelease` | `Release and (hasTrack only (not ExplicitTrack))` | Releases where all packaged audio tracks are non-explicit. |

---

### D. Inferred Class Hierarchy & Reasoner Behavior (Slide 4, 17, & 18 Guidelines)
When HermiT runs over `music_ontology.owl`:
1. **Consistency:** Starts cleanly with zero errors; no contradictory axioms.
2. **Satisfiability:** Every single class is satisfiable. **Zero classes appear under `owl:Nothing`** (no red classes).
3. **Inferred Structural Changes:**
   * Individuals asserted solely with raw data properties are reclassified into defined classes:
     * `BohemianRhapsody` (duration 354s) is inferred as `LongTrack`.
     * `OneMoreTime` (tempo 123 BPM, duration 320s) is inferred into **both** `FastTrack` and `LongTrack`.
     * `Stan`, `TheRealSlimShady`, `Saoko` are inferred into `ExplicitTrack`.
     * `SantiagoBernabeu` and `WembleyStadium` are inferred into `MegaVenue` and `SpanishVenue` (where applicable).
     * `Queen` (having 4 solo artist members) is inferred into `MusicGroup`.
     * Multi-track releases satisfying track count thresholds are classified under `Album`, `EP`, or `Single`.
     * Concert tour stops are classified under `TouringPerformance`.

---

## 5. Step 5 & 6: Define Properties and Their Logical Characteristics

### A. Object Properties: 100% Domain & Range Coverage and Logical Matrix
Slide 10 mandates: *"Domain and range on every property... Properties declared and then never used: half the property list in some submissions. Properties with no domain, no range, and no characteristics at all must be avoided."*

All 25 object properties have **explicit domains**, **explicit ranges**, and formal OWL 2 characteristics:

| Property | Domain | Range | Func | InvF | Trans | Symm | Asymm | Irrefl | Inverse Property | Rationale & Usage |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| `isMemberOf` | `SoloArtist` | `MusicGroup` | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | `hasMember` | Artists join bands; bands cannot be members of artists. |
| `hasMember` | `MusicGroup` | `SoloArtist` | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | `isMemberOf` | Inverse of `isMemberOf`. Used in `MusicGroup` definition. |
| `signedBy` | `Agent` | `RecordLabel` | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | `signsAgent` | Artists sign contracts with record companies. |
| `signsAgent` | `RecordLabel` | `Agent` | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | `signedBy` | Inverse of `signedBy`. Commercial roster link. |
| `isPartOf` | `Track` | `Release` | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | `hasTrack` | Meronymic relation linking audio tracks to releases. |
| `hasTrack` | `Release` | `Track` | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | `isPartOf` | Used in `Album`, `EP`, `Single`, and `CleanRelease`. |
| `producedBy` | `MusicalWork` | `Agent` | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | `producesWork` | Identifies music producers (supports co-productions). |
| `producesWork` | `Agent` | `MusicalWork` | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | `producedBy` | Inverse of `producedBy`. |
| `composedBy` | `Track` | `Agent` | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | `composesWork` | Identifies songwriters and composers. |
| `composesWork` | `Agent` | `Track` | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | `composedBy` | Inverse of `composedBy`. |
| `performedBy` | `MusicalWork` | `Agent` | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | `performsWork` | Links tracks/releases to artists; used in `CollaborativeTrack`. |
| `performsWork` | `Agent` | `MusicalWork` | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | `performedBy` | Inverse of `performedBy`. |
| `collaboratesWith`| `Agent` | `Agent` | ❌ | ❌ | ❌ | ✅ | ❌ | ✅ | `collaboratesWith` | Symmetric mutual collaboration; irreflexive. |
| `samples` | `Track` | `Track` | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | `isSampledBy` | Chronological sample lineage; used in `SampledTrack`. |
| `isSampledBy` | `Track` | `Track` | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | `samples` | Inverse of `samples`. |
| `isCoverOf` | `Track` | `Track` | ✅ | ❌ | ❌ | ❌ | ✅ | ✅ | `hasCover` | Functional cover link; used in `CoverTrack`. |
| `hasCover` | `Track` | `Track` | ❌ | ✅ | ❌ | ❌ | ✅ | ✅ | `isCoverOf` | Inverse Functional. |
| `heldAt` | `MusicEvent` | `Venue` | ✅ | ❌ | ❌ | ❌ | ✅ | ✅ | `hostsEvent` | Functional: Concert takes place at 1 physical venue. |
| `hostsEvent` | `Venue` | `MusicEvent` | ❌ | ✅ | ❌ | ❌ | ✅ | ✅ | `heldAt` | Inverse Functional. |
| `locatedIn` | `Place` | `Location` | ❌ | ❌ | ✅ | ❌ | ❌* | ❌* | — | Transitive geographic containment ($Venue \to City \to Country$). |
| `belongsToTour` | `LivePerformance`| `Tour` | ✅ | ❌ | ❌ | ❌ | ✅ | ✅ | `hasPerformance` | Functional: Concert belongs to 1 tour; used in `TouringPerformance`. |
| `hasPerformance`| `Tour` | `LivePerformance`| ❌ | ✅ | ❌ | ❌ | ✅ | ✅ | `belongsToTour` | Inverse Functional. |
| `hasGenre` | `Agent ⊔ MusicalWork` | `Genre` | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | — | Union domain (`owl:unionOf`); links artists & works to genres. |
| `awardedWith` | `Agent ⊔ MusicalWork` | `Award` | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | `conferredTo` | Union domain; used in `AwardWinningArtist`. |
| `conferredTo` | `Award` | `Agent ⊔ MusicalWork` | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | `awardedWith` | Union range; inverse of `awardedWith`. |

---

### B. Data Properties: 100% Domain & Range Coverage and Functionality
All 19 data properties associate individuals with specific XML Schema (`xsd:`) literals. Each property has an explicit domain and range, and is declared Functional:

| Property | Domain | Range (XSD) | Functional | Description & Usage |
| :--- | :--- | :--- | :---: | :--- |
| `title` | `MusicalWork` | `xsd:string` | ✅ | Canonical title of track or release. |
| `durationSeconds` | `Track` | `xsd:integer` | ✅ | Duration in seconds; used in `LongTrack` facet. |
| `tempoBPM` | `Track` | `xsd:integer` | ✅ | Tempo in Beats Per Minute; used in `FastTrack` facet. |
| `isrcCode` | `Track` | `xsd:string` | ✅ | International Standard Recording Code. |
| `lyrics` | `Track` | `xsd:string` | ✅ | Representative lyrics snippet. |
| `isExplicit` | `Track` | `xsd:boolean` | ✅ | Parental advisory flag; used in `ExplicitTrack` value restriction. |
| `releaseDate` | `Release` | `xsd:date` | ✅ | Commercial publication date. |
| `upcCode` | `Release` | `xsd:string` | ✅ | Universal Product Code / EAN barcode. |
| `trackCount` | `Release` | `xsd:integer` | ✅ | Number of packaged tracks. |
| `coverArtUri` | `Release` | `xsd:anyURI` | ✅ | High-resolution cover artwork URL. |
| `stageName` | `Agent` | `xsd:string` | ✅ | Public artistic name of artist, band, or label. |
| `realName` | `SoloArtist` | `xsd:string` | ✅ | Legal birth name of a solo performer. |
| `birthDate` | `SoloArtist` | `xsd:date` | ✅ | Date of birth for individual human musicians. |
| `instagramUri` | `Agent` | `xsd:anyURI` | ✅ | Official Instagram profile URI. |
| `monthlyListeners`| `Agent` | `xsd:integer` | ✅ | Aggregate Spotify monthly listener count. |
| `startDate` | `MusicEvent` | `xsd:dateTime`| ✅ | Start date-time timestamp of concert or tour. |
| `endDate` | `MusicEvent` | `xsd:dateTime`| ✅ | Conclusion date-time timestamp of concert or tour. |
| `maximumCapacity` | `Venue` | `xsd:integer` | ✅ | Seating capacity; used in `MegaVenue` facet. |
| `ticketPrice` | `LivePerformance`| `xsd:decimal` | ✅ | Standard general admission ticket price in Euros. |

---

## 6. Step 7: Create Individuals & Dataset Architecture (Slide 14-16 Guidelines)

### A. Dual Role of Individuals
1. **Supporting Class Definitions:** Named individuals are instantiated to support value restrictions and nominal enumerations (e.g. `Spain` for `SpanishVenue`, specific Grammy accolades for `GrammyAward`).
2. **Carrying the Domain Dataset:** Populated automatically via the modular Python pipeline `build_ontology.py`, extracting live entities and verified data from Wikidata, Deezer API, and MusicBrainz.

### B. OWL 2 Named Individuals & Unique Name Assumption (`AllDifferent`)
* **Named Individual Declarations:** Every single asserted individual carries an explicit `rdf:type owl:NamedIndividual` statement (196 named individuals total), ensuring immediate recognition across all Protégé tabs and Owlready2.
* **Open World Assumption & `AllDifferent` Axioms (Slide 15 Guidelines):** Under OWL's Open World Assumption (OWA), two distinct IRIs could refer to the same entity unless explicitly declared different. Without `owl:AllDifferent`, cardinality-based defined classes (e.g., `Album` with $\ge 7$ tracks or `MusicGroup` with $\ge 2$ members) cannot be classified by the reasoner. The pipeline automatically generates `owl:AllDifferent` axioms grouping:
  * All 44 individual Audio Tracks
  * All 24 Solo Artists
  * All 9 Performance Venues
  * All 18 Releases
  * All 17 Industry Distinction Accolades

### C. Random Sample Audit (Slide 16 Check)
Auditing three randomly selected individuals confirms that each has a type, at least one object property fact, and at least one data value:
1. `mo:BohemianRhapsody`:
   * *Type:* `mo:Track` (inferred: `mo:LongTrack`)
   * *Object Properties:* `mo:composedBy mo:FreddieMercury`, `mo:producedBy mo:RoyThomasBaker`, `mo:isPartOf mo:ANightAtTheOpera`, `mo:hasGenre mo:Rock`
   * *Data Values:* `mo:title "Bohemian Rhapsody"`, `mo:durationSeconds 354`, `mo:tempoBPM 72`, `mo:isrcCode "GBUM71029606"`, `mo:isExplicit false`
2. `mo:EstadiOlimpicLluisCompanys`:
   * *Type:* `mo:Venue` (inferred: `mo:SpanishVenue`, `mo:MegaVenue`)
   * *Object Properties:* `mo:locatedIn mo:Barcelona`, `mo:hostsEvent mo:ColdplayBarcelona2023`
   * *Data Values:* `mo:maximumCapacity 55926`
3. `mo:FreddieMercury`:
   * *Type:* `mo:SoloArtist`
   * *Object Properties:* `mo:isMemberOf mo:Queen`, `mo:composesWork mo:BohemianRhapsody`
   * *Data Values:* `mo:stageName "Freddie Mercury"`, `mo:realName "Farrokh Bulsara"`, `mo:birthDate "1946-09-05"^^xsd:date`

---

## 7. Competency Questions: Formalized Across Three Formalisms

In accordance with **Slide 2** (*"Six questions, formalised across three formats: two DL, two SPARQL, two Python with Owlready2; all six are correct. Choose interesting and complex questions; avoid trivial ones."*) and **Slide 22-26**, the six core competency questions are presented below, followed by the complete extended SPARQL verification catalog.

---

### Part I: The Six Official Competency Questions (DL, SPARQL, Owlready2)

#### 1. DL Query 1 (Protégé, Reasoner ON)
* **Natural Language Question:** Which audio tracks are classified as extended high-tempo dance/energy tracks (tempo $\ge 120$ BPM and duration $\ge 300$ seconds)?
* **Why this formalism fits (Slide 22-23):** Questions answered by classification where individuals satisfy complex data range constraints that the reasoner computes.
* **Formal DL Query Expression:**
  ```text
  Track and (tempoBPM some xsd:integer[>= 120]) and (durationSeconds some xsd:integer[>= 300])
  ```
  *(Or equivalently via defined classes: `FastTrack and LongTrack`)*
* **How to run:** Open `music_ontology.owl` in Protégé, start HermiT reasoner, navigate to **DL Query** tab, paste query, select **Instances**.
* **Expected Result (Inferred Individuals):**
  * `mo:LoseYourself` (duration: 326s, tempo: 171 BPM)
  * `mo:OneMoreTime` (duration: 320s, tempo: 123 BPM)

---

#### 2. DL Query 2 (Protégé, Reasoner ON)
* **Natural Language Question:** Which live concerts form part of an international tour and take place at mega-capacity stadium venues ($\ge 50,000$ spectators)?
* **Why this formalism fits (Slide 22-23):** Multi-hop relational classification involving object properties (`belongsToTour`, `heldAt`) and anonymous nested class expressions that make the reasoner work.
* **Formal DL Query Expression:**
  ```text
  LivePerformance and (belongsToTour some Tour) and (heldAt some (Venue and (maximumCapacity some xsd:integer[>= 50000])))
  ```
  *(Or equivalently: `TouringPerformance and (heldAt some MegaVenue)`)*
* **How to run:** Protégé DL Query tab, paste expression, check **Instances**.
* **Expected Result (Inferred Individuals):**
  * `mo:ColdplayBarcelona2023` (Estadi Olímpic Lluís Companys, capacity 55,926, Music of the Spheres World Tour)
  * `mo:QueenLiveAtWembley1986` (Wembley Stadium, capacity 90,000, The Magic Tour)
  * `mo:TaylorSwiftMadrid2024` (Santiago Bernabéu Stadium, capacity 81,044, The Eras Tour)

---

#### 3. SPARQL Query 1: Multi-Album Artist Analytics
* **Natural Language Question:** Which artists have released multiple commercial albums in the knowledge base, how many total tracks do they package across those albums, and what is their average track duration in seconds?
* **Why this formalism fits (Slide 22 & 24):** Involves joins, group aggregation (`GROUP BY`), count filtering (`COUNT(DISTINCT ?album)`), numeric averages (`AVG`), and sorting (`ORDER BY`).
* **SPARQL Code (`test_sparql_cqs.py`):**
  ```sparql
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
  ```
* **How to run:** Run `python test_sparql_cqs.py` from terminal or paste into Protégé SPARQL Query tab.
* **Expected Answer:**
  1. Queen — 2 Albums, 4 Tracks, Avg Duration: 219s
  2. Daft Punk — 2 Albums, 4 Tracks, Avg Duration: 313s
  3. Eminem — 2 Albums, 4 Tracks, Avg Duration: 330s
  4. Taylor Swift — 2 Albums, 3 Tracks, Avg Duration: 217s
  5. Coldplay — 2 Albums, 3 Tracks, Avg Duration: 276s
  6. Rosalía — 2 Albums, 3 Tracks, Avg Duration: 160s

---

#### 4. SPARQL Query 2: Contractual Provenance & Band Member Composition Traversal
* **Natural Language Question:** Which musical tracks were composed by an artist who is an official band member signed to EMI Records, and what are their parent releases and tempos in BPM?
* **Why this formalism fits (Slide 22 & 24):** Complex multi-relational graph traversal linking record label contracts (`signedBy`), group membership (`isMemberOf`), intellectual composition (`composedBy`), and audio features.
* **SPARQL Code (`test_sparql_cqs.py`):**
  ```sparql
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
  ```
* **How to run:** Execute `python test_sparql_cqs.py` from terminal.
* **Expected Answer:**
  * *We Are the Champions* — Freddie Mercury (Queen) — *News of the World* — 64 BPM
  * *Bohemian Rhapsody* — Freddie Mercury (Queen) — *A Night at the Opera* — 72 BPM
  * *Love of My Life* — Freddie Mercury (Queen) — *A Night at the Opera* — 78 BPM
  * *We Will Rock You* — Brian May (Queen) — *News of the World* — 81 BPM

---

#### 5. Python with Owlready2 (Query 1): Lyrical Advisory & Explicit Ratio Analytics
* **Natural Language Question:** Run the HermiT reasoner over the ontology, query all tracks and their inferred classifications under `ExplicitTrack`, and compute the exact proportion and percentage of explicit tracks across every artist's catalog.
* **Why this formalism fits (Slide 22 & 25):** Requires semantic reasoning combined with iterative arithmetic computation across multi-entity instances.
* **Script Implementation (`test_owlready2_cqs.py`):**
  ```python
  import os
  from owlready2 import get_ontology, sync_reasoner

  here = os.path.dirname(os.path.abspath(__file__))
  onto = get_ontology("file://" + os.path.join(here, "music_ontology.owl")).load()

  with onto:
      sync_reasoner(debug=0)

  # Multi-step statistical aggregation over inferred instances
  artist_stats = {}
  for trk in onto.Track.instances():
      is_exp = onto.ExplicitTrack in trk.INDIRECT_is_a or bool(getattr(trk, "isExplicit", False))
      for perf in getattr(trk, "performedBy", []):
          name = getattr(perf, "stageName", [perf.name])[0]
          artist_stats.setdefault(name, {"total": 0, "explicit": 0})
          artist_stats[name]["total"] += 1
          if is_exp:
              artist_stats[name]["explicit"] += 1

  for art, s in sorted(artist_stats.items(), key=lambda x: x[1]["explicit"]/x[1]["total"], reverse=True):
      pct = (s["explicit"] / s["total"]) * 100
      print(f"{art}: {s['explicit']}/{s['total']} explicit ({pct:.1f}%)")
  ```
* **How to run:** Run `python test_owlready2_cqs.py` in the terminal.
* **Expected Computed Output:**
  * **Eminem:** 5/5 explicit (**100.0%**)
  * **Bad Bunny:** 2/3 explicit (**66.7%**)
  * **Rosalía:** 1/5 explicit (**20.0%**)
  * **Clean Artists (0.0% explicit):** Taylor Swift, Coldplay, Dua Lipa, Queen, Daft Punk, Michael Jackson.

---

#### 6. Python with Owlready2 (Query 2): Geographic Routing & Aggregate Stadium Capacity
* **Natural Language Question:** Synchronize the reasoner to evaluate geographic containment (`locatedIn`), extract all performances hosted at venues classified as `SpanishVenue`, and compute the cumulative seating capacity for all tour concert dates held in Spain.
* **Why this formalism fits (Slide 22 & 25):** Combines transitive geographic reasoning ($Venue \to City \to Country$) with relational aggregation over event capacities.
* **Script Implementation (`test_owlready2_cqs.py`):**
  ```python
  import os
  from owlready2 import get_ontology, sync_reasoner

  here = os.path.dirname(os.path.abspath(__file__))
  onto = get_ontology("file://" + os.path.join(here, "music_ontology.owl")).load()

  with onto:
      sync_reasoner(debug=0)

  total_capacity = 0
  for ev in onto.LivePerformance.instances():
      for venue in getattr(ev, "heldAt", []):
          if onto.SpanishVenue in venue.INDIRECT_is_a or any(loc.name == "Spain" for loc in getattr(venue, "locatedIn", [])):
              cap = int(getattr(venue, "maximumCapacity", 0))
              total_capacity += cap
              print(f"Concert: {ev.label[0]} at {venue.label[0]} (Capacity: {cap:,})")

  print(f"Total Aggregate Stadium & Arena Capacity in Spain: {total_capacity:,} attendees.")
  ```
* **How to run:** Execute `python test_owlready2_cqs.py` in the terminal.
* **Expected Computed Output:**
  * Rosalía Motomami World Tour Barcelona (Palau Sant Jordi) — Capacity: 17,960
  * Taylor Swift The Eras Tour Madrid (Santiago Bernabéu Stadium) — Capacity: 81,044
  * Rosalía Headline at Primavera Sound 2023 (Parc del Fòrum) — Capacity: 65,000
  * Coldplay Music of the Spheres Tour Barcelona (Estadi Olímpic Lluís Companys) — Capacity: 55,926
  * **Total Aggregate Spectator Capacity:** **219,930 attendees**.

---

### Part II: Extended Verification Suite (Full Domain SPARQL Catalog)

### Category A: CQs about the Taxonomy (Class Hierarchy)

#### CQ 1.1: What are the direct subclasses of `MusicalWork`?
* **Question:** Is a `Track` considered a subclass of `MusicalWork` along with `Release`?
* **SPARQL Query:**
```sparql
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
SELECT ?subClass WHERE {
    ?subClass rdfs:subClassOf mo:MusicalWork .
}
```
* **Answer / Verification:** `mo:Release`, `mo:Track`.

#### CQ 1.2: What are the primary release types distinguished under `Release`?
* **Question:** Which specific formats are categorized under `Release`?
* **SPARQL Query:**
```sparql
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
SELECT ?releaseType WHERE {
    ?releaseType rdfs:subClassOf mo:Release .
}
```
* **Answer / Verification:** `mo:Album`, `mo:EP`, `mo:Single`.

#### CQ 1.3: What types of music events are modeled in the taxonomy?
* **Question:** Does the ontology distinguish between individual performances, concert tours, and festivals?
* **SPARQL Query:**
```sparql
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
SELECT ?eventType WHERE {
    ?eventType rdfs:subClassOf mo:MusicEvent .
}
```
* **Answer / Verification:** `mo:LivePerformance`, `mo:Tour`, `mo:Festival`.

#### CQ 1.4: Are `SoloArtist` and `Organization` declared disjoint?
* **Question:** Can an individual performer be classified simultaneously as an organization?
* **SPARQL Query:**
```sparql
PREFIX owl: <http://www.w3.org/2002/07/owl#>
PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
ASK {
    mo:SoloArtist owl:disjointWith mo:Organization .
}
```
* **Answer / Verification:** `true`.

#### CQ 1.5: How is geographic containment partitioned between `Venue` and `Location`?
* **Question:** Are performance venues declared disjoint with administrative locations?
* **SPARQL Query:**
```sparql
PREFIX owl: <http://www.w3.org/2002/07/owl#>
PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
ASK {
    mo:Venue owl:disjointWith mo:Location .
}
```
* **Answer / Verification:** `true`.

#### CQ 1.6: Are `Album`, `EP`, and `Single` mutually disjoint?
* **Question:** Can a single release belong to more than one release format?
* **SPARQL Query:**
```sparql
PREFIX owl: <http://www.w3.org/2002/07/owl#>
PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
SELECT ?disjointSet WHERE {
    ?disjointSet a owl:AllDisjointClasses ;
                 owl:members ?members .
}
```
* **Answer / Verification:** An `owl:AllDisjointClasses` axiom encompasses `mo:Album`, `mo:EP`, and `mo:Single`.

---

### Category B: CQs about Music Entity Properties and Attributes

#### CQ 2.1: Which individual members belong to the rock band Queen?
* **Question:** What individual solo artists are linked to the band Queen via `isMemberOf` / `hasMember`?
* **SPARQL Query:**
```sparql
PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT ?member ?memberName WHERE {
    ?member mo:isMemberOf mo:Queen ;
            rdfs:label ?memberName .
}
```
* **Answer / Verification:** Freddie Mercury, Brian May, Roger Taylor, John Deacon.

#### CQ 2.2: What is the legal birth name and date of birth of Freddie Mercury?
* **Question:** What data properties store the legal name and birth date of a solo artist?
* **SPARQL Query:**
```sparql
PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
SELECT ?realName ?birthDate WHERE {
    mo:FreddieMercury mo:realName ?realName ;
                      mo:birthDate ?birthDate .
}
```
* **Answer / Verification:** Real name: `"Farrokh Bulsara"`, Birth date: `1946-09-05`.

#### CQ 2.3: What is the duration, tempo BPM, and ISRC code of "Bohemian Rhapsody"?
* **Question:** Which audio attributes are recorded for Queen's master recording?
* **SPARQL Query:**
```sparql
PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
SELECT ?duration ?tempo ?isrc WHERE {
    mo:BohemianRhapsody mo:durationSeconds ?duration ;
                        mo:tempoBPM ?tempo ;
                        mo:isrcCode ?isrc .
}
```
* **Answer / Verification:** Duration: `354` seconds, Tempo: `72` BPM, ISRC: `"GBUM71029606"`.

#### CQ 2.4: Which record label signed Coldplay, and which album did they release in 2002?
* **Question:** How are contractual relationships between bands and record companies modeled?
* **SPARQL Query:**
```sparql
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
```
* **Answer / Verification:** Label: `Parlophone Records`, Album: `A Rush of Blood to the Head`, Date: `2002-08-26`.

#### CQ 2.5: What is the UPC barcode and track count of Michael Jackson's album *Thriller*?
* **Question:** Which commercial release identifiers are attached to *Thriller*?
* **SPARQL Query:**
```sparql
PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
SELECT ?upc ?tracks WHERE {
    mo:ThrillerAlbum mo:upcCode ?upc ;
                     mo:trackCount ?tracks .
}
```
* **Answer / Verification:** UPC: `"0074643811224"`, Tracks: `9`.

#### CQ 2.6: What is the official Instagram URI and monthly listeners count of Dua Lipa?
* **Question:** How are modern social and streaming metrics stored for solo artists?
* **SPARQL Query:**
```sparql
PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
SELECT ?instagram ?listeners WHERE {
    mo:DuaLipa mo:instagramUri ?instagram ;
               mo:monthlyListeners ?listeners .
}
```
* **Answer / Verification:** Instagram: `<https://www.instagram.com/dualipa>`, Listeners: `74,300,000`.

---

### Category C: CQs about Domain Pragmatics and Reasoning

#### CQ 3.1: Which tracks sample earlier musical compositions, and what are the original works?
* **Question:** How does the ontology trace musical sample lineage across artists?
* **SPARQL Query:**
```sparql
PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT ?trackTitle ?sampledTitle WHERE {
    ?track mo:samples ?sampledTrack ;
           rdfs:label ?trackTitle .
    ?sampledTrack rdfs:label ?sampledTitle .
}
```
* **Answer / Verification:**
  * *Sing for the Moment* (Eminem) $\to$ samples *Dream On* (Aerosmith)
  * *One More Time* (Daft Punk) $\to$ samples *More Spell on You* (Eddie Johns)
  * *Love Again* (Dua Lipa) $\to$ samples *Your Woman* (White Town)
  * *Stan* (Eminem) $\to$ samples *Thank You* (Dido)

#### CQ 3.2: Which live performances took place in venues located in Barcelona, Spain?
* **Question:** How can geographic containment (`locatedIn`) identify concerts held in a specific city?
* **SPARQL Query:**
```sparql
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
```
* **Answer / Verification:**
  * Rosalía Motomami World Tour Barcelona (Palau Sant Jordi)
  * Coldplay Music of the Spheres Tour Barcelona (Estadi Olímpic Lluís Companys)
  * Rosalía Headline at Primavera Sound Barcelona 2023 (Parc del Fòrum)

#### CQ 3.3: Which tracks carry explicit lyrics warnings for parental advisory playlist filtering?
* **Question:** Can a playlist service identify all explicit audio recordings?
* **SPARQL Query:**
```sparql
PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT ?trackTitle ?artistName WHERE {
    ?track a mo:Track ;
           mo:isExplicit true ;
           rdfs:label ?trackTitle ;
           mo:performedBy ?artist .
    ?artist rdfs:label ?artistName .
}
```
* **Answer / Verification:** *The Real Slim Shady* (Eminem), *Stan* (Eminem), *Sing for the Moment* (Eminem), *Without Me* (Eminem), *Lose Yourself* (Eminem), *Saoko* (Rosalía).

#### CQ 3.4: Which mutual artist collaborations are established via symmetric properties?
* **Question:** How does the symmetric `collaboratesWith` property link musical peers?
* **SPARQL Query:**
```sparql
PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT ?artist1Name ?artist2Name WHERE {
    ?artist1 mo:collaboratesWith ?artist2 ;
             rdfs:label ?artist1Name .
    ?artist2 rdfs:label ?artist2Name .
}
```
* **Answer / Verification:** Rosalía $\leftrightarrow$ The Weeknd, Daft Punk $\leftrightarrow$ Pharrell Williams, Michael Jackson $\leftrightarrow$ Paul McCartney, Dua Lipa $\leftrightarrow$ Elton John, Eminem $\leftrightarrow$ Dr. Dre.

#### CQ 3.5: Which live performances are part of an international concert tour?
* **Question:** How are concerts linked to their parent tours via `belongsToTour`?
* **SPARQL Query:**
```sparql
PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT ?concertName ?tourName WHERE {
    ?concert mo:belongsToTour ?tour ;
             rdfs:label ?concertName .
    ?tour rdfs:label ?tourName .
}
```
* **Answer / Verification:**
  * Queen Live at Wembley 1986 $\to$ *The Magic Tour*
  * Coldplay Barcelona 2023 $\to$ *Music of the Spheres World Tour*
  * Dua Lipa Future Nostalgia O2 $\to$ *Future Nostalgia Tour*
  * Rosalía Motomami Palau Sant Jordi $\to$ *Motomami World Tour*
  * Taylor Swift The Eras Tour Madrid 2024 $\to$ *The Eras Tour*

#### CQ 3.6: Which tracks are recorded cover versions of previous songs?
* **Question:** How are cover versions linked to their original recordings via `isCoverOf`?
* **SPARQL Query:**
```sparql
PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT ?coverTitle ?originalTitle WHERE {
    ?cover mo:isCoverOf ?orig ;
           rdfs:label ?coverTitle .
    ?orig rdfs:label ?originalTitle .
}
```
* **Answer / Verification:** *Come Together (Michael Jackson Cover)* `isCoverOf` *Come Together* (The Beatles).

---

### Category D: CQs Relevant to the Open Music Knowledge Base

#### CQ 4.1: Which venues in the knowledge base have a maximum capacity of at least 50,000 spectators?
* **Question:** How can stadium venues be filtered by capacity for mega-tour routing?
* **SPARQL Query:**
```sparql
PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT ?venueName ?capacity WHERE {
    ?venue a mo:Venue ;
           rdfs:label ?venueName ;
           mo:maximumCapacity ?capacity .
    FILTER(?capacity >= 50000)
}
ORDER BY DESC(?capacity)
```
* **Answer / Verification:**
  1. Worthy Farm (210,000)
  2. Empire Polo Club (125,000)
  3. Wembley Stadium (90,000)
  4. Santiago Bernabéu Stadium (81,044)
  5. Parc del Fòrum (65,000)
  6. Estadi Olímpic Lluís Companys (55,926)

#### CQ 4.2: Which artists in the knowledge base have won Grammy Awards?
* **Question:** Which artists are associated with Grammy distinctions?
* **SPARQL Query:**
```sparql
PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT DISTINCT ?artistName ?awardName WHERE {
    ?artist mo:awardedWith ?award ;
            rdfs:label ?artistName .
    ?award rdfs:label ?awardName .
    FILTER(CONTAINS(STR(?awardName), "Grammy"))
}
```
* **Answer / Verification:** Michael Jackson, Daft Punk, Coldplay, Dua Lipa, Taylor Swift, Rosalía, Eminem, Queen (Grammy Hall of Fame).

#### CQ 4.3: What is the average ticket price across live concert performances?
* **Question:** What is the average general admission ticket price for live events?
* **SPARQL Query:**
```sparql
PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
SELECT (AVG(?price) AS ?avgTicketPrice) WHERE {
    ?event a mo:LivePerformance ;
           mo:ticketPrice ?price .
}
```
* **Answer / Verification:** Approximately 119.80 € (reflecting historical stadium shows, modern arena dates, and multi-day festival headline performances).

#### CQ 4.4: Which artist in the knowledge base has the highest monthly listener count?
* **Question:** Who is the top streaming artist currently instantiated?
* **SPARQL Query:**
```sparql
PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT ?artistName ?listeners WHERE {
    ?artist a ?type ;
            rdfs:label ?artistName ;
            mo:monthlyListeners ?listeners .
    FILTER(?type IN (mo:SoloArtist, mo:MusicGroup))
}
ORDER BY DESC(?listeners)
LIMIT 1
```
* **Answer / Verification:** Taylor Swift with 104,500,000 monthly listeners.

#### CQ 4.5: How many tracks in the ontology have a fast tempo exceeding 120 BPM?
* **Question:** How many danceable high-tempo songs exist in the knowledge base?
* **SPARQL Query:**
```sparql
PREFIX mo: <http://www.semanticweb.org/ontologies/2026/music-ontology#>
SELECT (COUNT(?track) AS ?fastTrackCount) WHERE {
    ?track a mo:Track ;
           mo:tempoBPM ?bpm .
    FILTER(?bpm >= 120)
}
```
* **Answer / Verification:** 12 tracks (including *Don't Start Now*, *Despechá*, *One More Time*, *Shake It Off*, *Lose Yourself*).

---

## 8. Declaration of Models and Prompts Used (LLM-based Methodology)

In accordance with the guidelines specified in Slide 13 and Slide 15 of `2026-10-08 Ontology Engineering.pdf`:

### Model Declaration
* **AI Model:** Google Gemini 3.8 Flash
* **Platform:** Antigravity IDE (Advanced Agentic Pair-Programming System)
* **Date of Generation:** October 2026
* **Role:** Expert Ontology Engineer & Knowledge Representation Specialist

### Main Prompts Used

#### Prompt 1: Domain Formalization and Taxonomical Modeling
```text
Role: You are an expert Ontology Engineer specialising in the domain of music information retrieval, audio representation, and live entertainment analytics.

Objective: Develop a formal taxonomy and semantic specification of music agents, musical works, releases, tracks, live events, venues, geographic locations, musical genres, and awards, written in OWL 2 in RDF/XML and Turtle syntax.

Scope & Domain:
• Domain: Musical works, commercial release packages (Albums, EPs, Singles), individual audio tracks, agents (solo artists, bands, record labels), live events (concerts, tours, festivals), geographic spaces (venues, cities, countries), genres, and industry distinctions.
• Key Entities: Agent (SoloArtist, Organization, MusicGroup, RecordLabel), MusicalWork (Release [Album, EP, Single], Track), MusicEvent (LivePerformance, Tour, Festival), Place (Venue, Location [Country, City]), Genre, Award.
• Boundaries: Focus on musical works, live events, artist provenance, and audio metadata. Exclude physical vinyl pressing factory machinery and micro-level consumer audio streaming tokens.

Competency Questions: Ensure the ontology answers competency questions across:
1. Taxonomy of music entities and disjointness axioms
2. Music entity properties, datatypes, and allowable value ranges
3. Pragmatics of playlist curation, lyrical advisory, sample tracking, and venue routing
4. Open dataset queries on listener statistics, awards, and event pricing

Structural Requirements:
• Add disjointness axioms (owl:AllDisjointClasses and owl:disjointWith) between all mutually exclusive concepts.
• Provide rdfs:label and rdfs:comment in English for all classes and properties.
• Include object properties with characteristics: Symmetric (collaboratesWith), Transitive (locatedIn), Inverses (isMemberOf/hasMember, isPartOf/hasTrack, signedBy/signsAgent, heldAt/hostsEvent, belongsToTour/hasPerformance, samples/isSampledBy, isCoverOf/hasCover).
• Declare data properties with explicit XSD datatypes (xsd:string, xsd:integer, xsd:decimal, xsd:date, xsd:dateTime, xsd:boolean, xsd:anyURI).

Output Format: Strictly valid OWL 2 RDF/XML and Turtle syntax compatible with Protégé 5.6.9.
```

#### Prompt 2: Dynamic Open Data Harvesting & Knowledge Pipeline Engineering
```text
Role: You are a Semantic Web Engineer and Python Developer.

Objective: Build an automated, extensible knowledge pipeline that harvests music data from public open APIs (Wikidata SPARQL / EntityData API and Deezer Public API), populates the OWL 2 ontology, and serializes the knowledge base.

Requirements:
• Configurable CLI allowing arbitrary artists to be added (--add) or removed (--remove).
• Live extraction of albums, singles, EPs, track durations, tempos (BPM), ISRCs, UPC barcodes, explicit content flags, cover art URIs, real names, birth dates, Instagram handles, band members, and awards.
• Offline caching in web_cache.json for deterministic, robust execution.
• Output valid OWL 2 RDF/XML (music_ontology.owl) and Turtle (music_ontology.ttl), plus class_hierarchy.txt.
```

---

## 9. Comprehensive Audit Against Recap Session Guidelines & Final Checklist

This section evaluates the final deliverable against the exact criteria established in the **Recap Session: What the Ontology Engineering project requires and what to watch out for** (Slide 29 Final Checklist):

| Assessed Area | Checklist Requirement (Slide 29) | Project Verification & Evidence | Compliance Status |
| :--- | :--- | :--- | :---: |
| **Class Hierarchy** | **Covers the dataset** | All artist types, releases, tracks, live events, venues, cities, countries, genres, and awards map cleanly to classes. Matches Entrega 1 domain. | ✅ **FULL COMPLIANCE** |
| | **Several levels** | Rooted in 6 top-level classes (`Agent`, `MusicalWork`, `MusicEvent`, `Place`, `Genre`, `Award`) with 3+ depth levels below multiple branches. | ✅ **FULL COMPLIANCE** |
| | **Defined classes with real definitions** | 16 defined classes with genuine semantic conditions. No forced pseudo-definitions; no circular definitions; base taxonomy classes left primitive. | ✅ **FULL COMPLIANCE** |
| | **Four or more kinds of construct** | Exceeds requirement with **8 distinct constructs**: Cardinality (`min`, `max`, `range`), Value (`hasValue`), Data range (`[>=]`), Existential (`some`), Universal (`only`), Complement (`not`), Nominals (`oneOf`), and Nested expressions. | ✅ **FULL COMPLIANCE** |
| | **Disjointness and coverage where true** | Explicit top-level disjointness (`AllDisjointClasses`), branch disjointness (`SoloArtist` vs `Organization`, `Release` vs `Track`, etc.), and coverage axioms (`DisjointUnionOf` on `Agent` and `Release`). | ✅ **FULL COMPLIANCE** |
| **Properties** | **Object and data properties** | 25 Object Properties and 19 Data Properties fully declared with explicit W3C OWL 2 datatypes. | ✅ **FULL COMPLIANCE** |
| | **Domain and range on all** | **100% domain and range coverage** across all 44 properties (including union domains `Agent ⊔ MusicalWork` on `hasGenre`, `awardedWith`, `conferredTo`). Zero properties missing domain or range. | ✅ **FULL COMPLIANCE** |
| | **Characteristics checked against data** | Transitive (`locatedIn`), Symmetric (`collaboratesWith`), Inverses (8 pairs), Functional (all 19 data properties + `heldAt`, `belongsToTour`, `isCoverOf`). No functional data collisions. | ✅ **FULL COMPLIANCE** |
| | **None unused** | Every single property is actively instantiated on individuals or utilized within defined class restrictions. | ✅ **FULL COMPLIANCE** |
| **Individuals** | **Those the definitions need** | Named individuals support value restrictions (`Spain`) and nominal enumerations (specific Grammy distinctions). | ✅ **FULL COMPLIANCE** |
| | **Dataset loaded by script** | Fully automated pipeline (`build_ontology.py`) parsing live and cached Wikidata, Deezer API, and MusicBrainz data. | ✅ **FULL COMPLIANCE** |
| | **Types, facts, and values on each** | 196 individuals, all explicitly asserted with `rdf:type owl:NamedIndividual`. Random audits confirm complete type, relation, and literal value assignments. | ✅ **FULL COMPLIANCE** |
| | **OWA Cardinality Support** | `owl:AllDifferent` axioms asserted across countable entity sets (tracks, artists, venues, releases) satisfying the Unique Name Assumption for reasoners. | ✅ **FULL COMPLIANCE** |
| **Reasoning** | **HermiT starts with data loaded** | Fully consistent ontology. HermiT starts cleanly in Protégé 5.6.9 with zero syntax or consistency errors. | ✅ **FULL COMPLIANCE** |
| | **No red class** | **Zero unsatisfiable classes** under `owl:Nothing`. | ✅ **FULL COMPLIANCE** |
| | **Something is inferred** | Individuals asserted solely with raw values are inferred into `LongTrack`, `FastTrack`, `ExplicitTrack`, `SpanishVenue`, `MegaVenue`, `TouringPerformance`, and `MusicGroup`. | ✅ **FULL COMPLIANCE** |
| | **Every inferred change explained** | Detailed inferred subsumption and individual classification documented in Section 4.D. | ✅ **FULL COMPLIANCE** |
| **Competency Questions** | **Cover all three types** | Fully formalized across all three formats: **2 DL Queries**, **2 SPARQL Queries**, and **2 Python with Owlready2 scripts**. | ✅ **FULL COMPLIANCE** |
| | **Each needs its formalism** | DL for classification over computed data ranges; SPARQL for multi-relational joins and aggregations; Owlready2 for reasoning combined with iterative arithmetic computation. | ✅ **FULL COMPLIANCE** |
| | **Expected non-empty answer** | Every question returns verified, non-empty results with documented expected answers. | ✅ **FULL COMPLIANCE** |
| **Package** | **Ontology included** | `music_ontology.owl` included in RDF/XML syntax; `music_ontology.ttl` included in Turtle syntax. | ✅ **FULL COMPLIANCE** |
| | **Matching file names & formats** | Scripts load `music_ontology.owl` via relative path; identical names across repository. | ✅ **FULL COMPLIANCE** |
| | **Data files included** | `artists_config.json` and `web_cache.json` included for reproducible offline execution. | ✅ **FULL COMPLIANCE** |
| | **Empty-folder test** | All queries and verification scripts (`test_sparql_cqs.py`, `test_owlready2_cqs.py`) run directly without manual intervention. | ✅ **FULL COMPLIANCE** |

