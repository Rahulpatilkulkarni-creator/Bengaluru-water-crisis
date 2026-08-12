import pdfplumber
import csv

with pdfplumber.open('data/raw/lakes_inventory_vol1_overview.pdf') as pdf:
    page = pdf.pages[122]
    raw_table = page.extract_tables()[1]

data_rows = raw_table[3:]

columns = [
    'Taluk', 'Hobli',
    'Kere_E', 'Kere_D', 'Kere_Total',
    'Katte_E', 'Katte_D', 'Katte_Total',
    'Kunte_E', 'Kunte_D', 'Kunte_Total',
    'Total_E', 'Total_D', 'Total_Total'
]

cleaned_rows = []
current_taluk = None

for row in data_rows:
    if row[0]:
        current_taluk = row[0].replace('\n', ' ').strip()

    if row[1] in ('Sub-Total', 'Total'):
        hobli = row[1]
    else:
        hobli = row[3]

    numbers = [v.replace(' ', '') for v in row[4:] if v not in (None, '')]

    if hobli == 'Total':
        current_taluk = 'ALL'

    cleaned_rows.append([current_taluk, hobli] + numbers)

for r in cleaned_rows:
    print(r)

print(f"\nTotal rows: {len(cleaned_rows)}")

with open('data/processed/table_4_3_water_bodies.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(columns)
    writer.writerows(cleaned_rows)

print("Saved to data/processed/table_4_3_water_bodies.csv")
