import pdfplumber
import csv

def decode_hobli(cell):
    if not cell:
        return None
    chars = [c for c in cell.split('\n') if c.strip()]
    return ''.join(reversed(chars))

rows_out = []
current_hobli = None

with pdfplumber.open('data/raw/lakes_inventory_vol1_overview.pdf') as pdf:
    for page_num in [129, 130, 131]:
        page = pdf.pages[page_num]
        table = page.extract_tables()[1]
        data_rows = table[2:]

        for row in data_rows:
            sno, name, extent, _, _, converted_to, hobli_raw = row[:7]

            decoded = decode_hobli(hobli_raw)
            if decoded:
                current_hobli = decoded

            if not sno and not name:
                if rows_out and converted_to:
                    rows_out[-1][3] += ' ' + converted_to.replace('\n', ' ').strip()
                continue

            if not sno or not name:
                continue

            clean_name = name.replace('\n', ' ').strip()
            clean_extent = (extent or '').replace('≈', '').strip()
            clean_converted = (converted_to or '').replace('\n', ' ').strip()

            rows_out.append([sno.strip('.'), clean_name, clean_extent, clean_converted, current_hobli])

for r in rows_out:
    print(r)

print(f"\nTotal rows: {len(rows_out)}")

with open('data/processed/table_4_7_disused_lakes.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['SNo', 'WaterBodyName', 'Extent_AG', 'ConvertedTo', 'Hobli'])
    writer.writerows(rows_out)

print("Saved to data/processed/table_4_7_disused_lakes.csv")
