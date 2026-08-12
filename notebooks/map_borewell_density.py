import geopandas as gpd
import matplotlib.pyplot as plt
import sqlite3
import pandas as pd

# Load ward boundaries
wards = gpd.read_file('data/raw/bbmp_wards.geojson')

# Load borewell counts from the database
conn = sqlite3.connect('bengaluru_water.db')
borewells = pd.read_sql('SELECT * FROM borewell_count_by_ward', conn)
conn.close()

# Merge borewell counts onto ward geometries
merged = wards.merge(borewells, left_on='KGISWardName', right_on='ward_name', how='left')
merged['borewell_count'] = merged['borewell_count'].fillna(0)

print(f"Wards with geometry: {len(wards)}")
print(f"Wards with borewell data merged: {merged['borewell_count'].notna().sum()}")

# Build the choropleth
fig, ax = plt.subplots(1, 1, figsize=(12, 12))

merged.plot(
    column='borewell_count',
    cmap='YlOrRd',            # Yellow -> Orange -> Red: light = low, dark = high stress
    linewidth=0.3,
    edgecolor='grey',
    legend=True,
    legend_kwds={'label': 'Number of Borewells', 'shrink': 0.6},
    ax=ax
)

ax.set_title('Borewell Density by BBMP Ward, Bengaluru', fontsize=16, fontweight='bold')
ax.set_axis_off()  # hide lat/long axis ticks, cleaner look

plt.tight_layout()
plt.savefig('outputs/borewell_density_map.png', dpi=200, bbox_inches='tight')
print("Saved to outputs/borewell_density_map.png")

plt.show()
