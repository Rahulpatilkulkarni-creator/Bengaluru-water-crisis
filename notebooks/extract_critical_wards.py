import pdfplumber
import re
import csv

pattern = re.compile(r'^(\d+)\s+(\d+)\s+(.+?)\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)$')

rows_out = []

with pdfplumber.open('data/raw/groundwater_critical_wards.pdf') as pdf:
    for page_num in [4, 5, 6]:  # PDF pages 5, 6, 7 (0-indexed)
        text = pdf.pages[page_num].extract_text()
        for line in text.split('\n'):
            match = pattern.match(line.strip())
            if match:
                sl_no, ward_no, ward_name, lat, lon = match.groups()
                rows_out.append([sl_no, ward_no, ward_name.strip(), lat, lon])

print(f"Total critical wards extracted: {len(rows_out)}")
for r in rows_out[:5]:
    print(r)
print("...")
for r in rows_out[-5:]:
    print(r)

with open('data/processed/critical_wards_groundwater.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['SlNo', 'WardNo', 'WardName', 'Latitude', 'Longitude'])
    writer.writerows(rows_out)

print("Saved to data/processed/critical_wards_groundwater.csv")
