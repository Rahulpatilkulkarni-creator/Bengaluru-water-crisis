import pandas as pd

critical = pd.read_csv('data/processed/critical_wards_matched.csv')
borewells = pd.read_csv('data/processed/borewell_count_by_ward.csv')

# Get the set of current ward names flagged as critical
critical_ward_names = set(critical['current_ward_name'])
print(f"Total unique critical wards (after dedup): {len(critical_ward_names)}")

# Rank all wards by borewell density
borewells_sorted = borewells.sort_values('borewell_count', ascending=False).reset_index(drop=True)
borewells_sorted['rank'] = borewells_sorted.index + 1
borewells_sorted['is_critical'] = borewells_sorted['ward_name'].isin(critical_ward_names)

# Check overlap in top 20, top 40, top 80 by borewell density
for n in [20, 40, 80]:
    top_n = borewells_sorted.head(n)
    overlap = top_n['is_critical'].sum()
    print(f"Top {n} wards by borewell density: {overlap} ({overlap/n*100:.0f}%) are on the official critical-wards list")

# Save full comparison
borewells_sorted.to_csv('data/processed/borewell_critical_overlap.csv', index=False)
print("\nSaved to data/processed/borewell_critical_overlap.csv")

# Show the top 15 wards with critical-flag status alongside
print("\nTop 15 wards by borewell density:")
print(borewells_sorted.head(15)[['rank', 'ward_name', 'borewell_count', 'is_critical']].to_string(index=False))
