import geopandas as gpd
import pandas as pd
from shapely.geometry import Point

wards = gpd.read_file('data/raw/bbmp_wards.geojson')
critical = pd.read_csv('data/processed/critical_wards_groundwater.csv')

# Convert critical wards lat/long into point geometries
critical['geometry'] = critical.apply(lambda r: Point(r['Longitude'], r['Latitude']), axis=1)
critical_gdf = gpd.GeoDataFrame(critical, geometry='geometry', crs='EPSG:4326')

# Spatial join: find which CURRENT ward polygon each critical-ward point falls inside
joined = gpd.sjoin(critical_gdf, wards, how='left', predicate='within')

print(f"Critical ward points: {len(critical_gdf)}")
print(f"Matched to a current ward polygon: {joined['KGISWardName'].notna().sum()}")
print(f"Unmatched: {joined['KGISWardName'].isna().sum()}")

# Show old name vs matched current ward name side-by-side, to see how much they differ
comparison = joined[['WardName', 'KGISWardName', 'KGISWardNo']].rename(
    columns={'WardName': 'old_ward_name_2025_report', 'KGISWardName': 'current_ward_name', 'KGISWardNo': 'current_ward_no'}
)
print(comparison.to_string(index=False))

comparison.to_csv('data/processed/critical_wards_matched.csv', index=False)
print("\nSaved to data/processed/critical_wards_matched.csv")
