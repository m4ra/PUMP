import json
from openpyxl import load_workbook
from datetime import datetime

path = "CMO-Historical-Data-Monthly.xlsx"
wb = load_workbook(path, read_only=True, data_only=True)
ws = wb["Monthly Prices"]

header_row = None
phos_col = None
date_col = 1  # default guess; will be adjusted if needed

for row in ws.iter_rows():
    values = [cell.value for cell in row]
    if any(v == "Phosphate rock" for v in values):
        header_row = row[0].row
        phos_col = values.index("Phosphate rock") + 1
        break

if header_row is None:
    raise ValueError("Could not find 'Phosphate rock' in the Monthly Prices sheet.")

data = {}

def normalize_month(value):
    if isinstance(value, datetime):
        return f"{value.year}/{value.month:02d}"
    s = str(value).strip()
    if "M" in s:
        year = s[:4]
        month = s.split("M", 1)[1]
        return f"{year}/{int(month):02d}"
    return None

for row in ws.iter_rows(min_row=header_row + 1):
    date_value = row[0].value
    key = normalize_month(date_value)
    if key is None:
        continue
    value = row[phos_col - 1].value
    if value is None or value == "":
        continue
    try:
        data[key] = float(value)
    except (TypeError, ValueError):
        continue

with open('data.json', 'w') as file:
    file.write(json.dumps(data, indent=4))

for key, value in data.items():
    print(key, value)
