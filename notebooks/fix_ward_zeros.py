import geopandas as gpd
import pandas as pd
import sqlite3

wards = gpd.read_file('data/raw/bbmp_wards.geojson')
all_ward_names = wards[['KGISWardName']].drop_duplicates()

conn = sqlite3.connect('bengaluru_water.db')
existing = pd.read_sql('SELECT ward_name, borewell_count FROM borewell_count_by_ward', conn)

# Merge to find which wards are missing, fill with 0
merged = all_ward_names.merge(existing, left_on='KGISWardName', right_on='ward_name', how='left')
merged['borewell_count'] = merged['borewell_count'].fillna(0).astype(int)
merged = merged[['KGISWardName', 'borewell_count']].rename(columns={'KGISWardName': 'ward_name'})

print(f"Total wards after fill: {len(merged)}")
print(f"Wards with 0 borewells: {(merged['borewell_count'] == 0).sum()}")
print(merged[merged['borewell_count'] == 0])

# Replace the table with the complete version
conn.execute('DELETE FROM borewell_count_by_ward')
merged.to_sql('borewell_count_by_ward', conn, if_exists='append', index=False)
conn.commit()

# Also overwrite the CSV so both stay in sync
merged.to_csv('data/processed/borewell_count_by_ward.csv', index=False)

conn.close()
print("Updated database and CSV with complete 243-ward list.")
