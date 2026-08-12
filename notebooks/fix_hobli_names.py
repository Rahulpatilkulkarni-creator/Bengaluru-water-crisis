import csv

# Manual correction map for garbled/abbreviated Hobli names
HOBLI_FIX = {
    'Yelah.': 'Yelahanka',
    'Dapsuarnaa': 'Dasanapura',
    'KRPuram': 'Krishnarajapuram',
    'Pur': 'Krishnarajapuram',
    'Sajrapura': 'Sarjapura',
    'Uttarahaill': 'Uttarahalli',
    'Bidarahaill': 'Bidarahalli',
}

rows = []
with open('data/processed/table_4_7_disused_lakes.csv', newline='') as f:
    reader = csv.DictReader(f)
    for row in reader:
        row['Hobli'] = HOBLI_FIX.get(row['Hobli'], row['Hobli'])
        rows.append(row)

with open('data/processed/table_4_7_disused_lakes.csv', 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=['SNo', 'WaterBodyName', 'Extent_AG', 'ConvertedTo', 'Hobli'])
    writer.writeheader()
    writer.writerows(rows)

print("Fixed Hobli names and re-saved.")
