import sqlite3
import pandas as pd

DB_PATH = 'bengaluru_water.db'

conn = sqlite3.connect(DB_PATH)

# Run the schema file to create empty tables
with open('sql/schema.sql', 'r') as f:
    conn.executescript(f.read())

# --- Load Table 4.3 (water bodies by hobli) ---
wb = pd.read_csv('data/processed/table_4_3_water_bodies.csv')
wb['row_type'] = wb['Hobli'].apply(
    lambda x: 'grand_total' if x == 'Total' else ('sub_total' if x == 'Sub-Total' else 'hobli')
)
wb = wb.rename(columns={
    'Taluk': 'taluk', 'Hobli': 'hobli',
    'Kere_E': 'kere_existing', 'Kere_D': 'kere_disused', 'Kere_Total': 'kere_total',
    'Katte_E': 'katte_existing', 'Katte_D': 'katte_disused', 'Katte_Total': 'katte_total',
    'Kunte_E': 'kunte_existing', 'Kunte_D': 'kunte_disused', 'Kunte_Total': 'kunte_total',
    'Total_E': 'total_existing', 'Total_D': 'total_disused', 'Total_Total': 'total_waterbodies'
})
wb.to_sql('water_bodies_by_hobli', conn, if_exists='append', index=False)

# --- Load Table 4.7 (disused lakes) ---
disused = pd.read_csv('data/processed/table_4_7_disused_lakes.csv')
disused = disused.rename(columns={
    'SNo': 'original_sno', 'WaterBodyName': 'water_body_name',
    'Extent_AG': 'extent_acres_guntas', 'ConvertedTo': 'converted_to', 'Hobli': 'hobli'
})
disused.to_sql('disused_lakes', conn, if_exists='append', index=False)

# --- Load hobli lake loss summary ---
summary = pd.read_csv('data/processed/hobli_lake_loss_summary.csv')
summary = summary.rename(columns={
    'Taluk': 'taluk', 'Hobli': 'hobli',
    'Total_E': 'total_existing', 'Total_D': 'total_disused', 'Total_Total': 'total_waterbodies',
    'Disused_Pct': 'disused_pct', 'Total_Acres_Lost': 'total_acres_lost', 'Named_Lakes_Lost': 'named_lakes_lost'
})
summary.to_sql('hobli_lake_loss_summary', conn, if_exists='append', index=False)

# --- Load borewell counts by ward ---
borewells = pd.read_csv('data/processed/borewell_count_by_ward.csv')
borewells = borewells.rename(columns={'KGISWardName': 'ward_name', 'borewell_count': 'borewell_count'})
borewells.to_sql('borewell_count_by_ward', conn, if_exists='append', index=False)

conn.commit()

# Verify row counts
for table in ['water_bodies_by_hobli', 'disused_lakes', 'hobli_lake_loss_summary', 'borewell_count_by_ward']:
    count = conn.execute(f'SELECT COUNT(*) FROM {table}').fetchone()[0]
    print(f'{table}: {count} rows')

conn.close()
print(f"\nDatabase created at {DB_PATH}")
