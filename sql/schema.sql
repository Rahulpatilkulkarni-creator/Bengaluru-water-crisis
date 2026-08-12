-- Water bodies by Hobli (from Table-4.3, EMPRI-CLC 2018 report)
-- Includes individual hobli rows AND aggregate Sub-Total/Total rows,
-- distinguished by row_type, so analysts can filter as needed.
CREATE TABLE water_bodies_by_hobli (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    taluk TEXT NOT NULL,
    hobli TEXT NOT NULL,
    row_type TEXT NOT NULL CHECK(row_type IN ('hobli', 'sub_total', 'grand_total')),
    kere_existing INTEGER,
    kere_disused INTEGER,
    kere_total INTEGER,
    katte_existing INTEGER,
    katte_disused INTEGER,
    katte_total INTEGER,
    kunte_existing INTEGER,
    kunte_disused INTEGER,
    kunte_total INTEGER,
    total_existing INTEGER,
    total_disused INTEGER,
    total_waterbodies INTEGER
);

-- Named disused lakes with acreage lost and what replaced them (Table-4.7)
CREATE TABLE disused_lakes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    original_sno INTEGER,
    water_body_name TEXT NOT NULL,
    extent_acres_guntas REAL,
    converted_to TEXT,
    hobli TEXT NOT NULL
);

-- Derived summary: disused % and acreage lost per hobli
CREATE TABLE hobli_lake_loss_summary (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    taluk TEXT NOT NULL,
    hobli TEXT NOT NULL UNIQUE,
    total_existing INTEGER,
    total_disused INTEGER,
    total_waterbodies INTEGER,
    disused_pct REAL,
    total_acres_lost REAL,
    named_lakes_lost INTEGER
);

-- Borewell counts per BBMP ward (from spatial join of OpenCity KML + DataMeet ward boundaries)
CREATE TABLE borewell_count_by_ward (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ward_name TEXT NOT NULL UNIQUE,
    borewell_count INTEGER NOT NULL
);
