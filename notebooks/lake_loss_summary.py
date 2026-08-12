import pandas as pd

# Load Table 4.3: existing/disused counts by hobli
wb = pd.read_csv('data/processed/table_4_3_water_bodies.csv')

# Fix hobli name inconsistencies between Table 4.3 and Table 4.7
HOBLI_NAME_FIX = {
    '(Bangal.) Kasaba': 'Kasaba',
    'Yeshwanthpur': 'Yeshwanthpura',
}
wb['Hobli'] = wb['Hobli'].replace(HOBLI_NAME_FIX)

# Drop Sub-Total and Total rows — we only want individual hobli rows
hobli_rows = wb[~wb['Hobli'].isin(['Sub-Total', 'Total'])].copy()

# Calculate disused percentage per hobli (using Total_D / Total_Total)
hobli_rows['Disused_Pct'] = (hobli_rows['Total_D'] / hobli_rows['Total_Total'] * 100).round(1)

# Load Table 4.7: named disused lakes with acreage lost
disused = pd.read_csv('data/processed/table_4_7_disused_lakes.csv')
disused['Extent_AG'] = pd.to_numeric(disused['Extent_AG'], errors='coerce')

acreage_lost = disused.groupby('Hobli')['Extent_AG'].sum().reset_index()
acreage_lost.columns = ['Hobli', 'Total_Acres_Lost']

lake_count_lost = disused.groupby('Hobli').size().reset_index(name='Named_Lakes_Lost')

# Merge everything into one summary table
summary = hobli_rows[['Taluk', 'Hobli', 'Total_E', 'Total_D', 'Total_Total', 'Disused_Pct']]
summary = summary.merge(acreage_lost, on='Hobli', how='left')
summary = summary.merge(lake_count_lost, on='Hobli', how='left')

summary = summary.sort_values('Disused_Pct', ascending=False)

print(summary.to_string(index=False))

summary.to_csv('data/processed/hobli_lake_loss_summary.csv', index=False)
print("\nSaved to data/processed/hobli_lake_loss_summary.csv")
