import geopandas as gpd

# Load both datasets
wards = gpd.read_file('data/raw/bbmp_wards.geojson')
borewells = gpd.read_file('data/raw/borewells_bengaluru.kml')

print(f"Wards: {len(wards)}, Borewells: {len(borewells)}")
print(f"Wards CRS: {wards.crs}, Borewells CRS: {borewells.crs}")

# Ensure both are in the same CRS before joining
borewells = borewells.to_crs(wards.crs)

# Spatial join: for each borewell point, find which ward polygon contains it
joined = gpd.sjoin(borewells, wards, how='left', predicate='within')

print(f"\nJoined rows: {len(joined)}")
print(f"Borewells that matched a ward: {joined['KGISWardName'].notna().sum()}")
print(f"Borewells with NO matching ward (likely outside BBMP boundary): {joined['KGISWardName'].isna().sum()}")

# Count borewells per ward
borewell_counts = joined.groupby('KGISWardName').size().reset_index(name='borewell_count')
borewell_counts = borewell_counts.sort_values('borewell_count', ascending=False)

print("\nTop 10 wards by borewell count:")
print(borewell_counts.head(10))

# Save the ward-level summary
borewell_counts.to_csv('data/processed/borewell_count_by_ward.csv', index=False)
print("\nSaved to data/processed/borewell_count_by_ward.csv")
