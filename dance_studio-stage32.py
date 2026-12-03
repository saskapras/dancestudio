# === Stage 32: Импорт из CSV ===
# Project: DanceStudio
import csv
from io import StringIO
from collections import OrderedDict

def _build_field_map(header_row):
    cleaned = [h.strip().lower() for h in header_row]
    mapping = OrderedDict()
    for index, name in enumerate(cleaned):
        mapping[name] = index
    return mapping

def parse_csv_to_groups(csv_text, expected_headers=None):
    reader = csv.reader(StringIO(csv_text))
    rows = list(reader)
    if not rows:
        return []
    header_row = rows[0]
    if expected_headers:
        cleaned = [h.strip().lower() for h in header_row]
        missing = [h for h in expected_headers if h not in cleaned]
        if missing:
            raise ValueError(f"Missing expected headers: {missing}")
    field_map = _build_field_map(header_row)
    parsed_rows = []
    for row in rows[1:]:
        if all((cell or "").strip() == "" for cell in row):
            continue
        cleaned = [cell.strip() for cell in row]
        while len(cleaned) < len(field_map):
            cleaned.append("")
        record = OrderedDict()
        for header, index in field_map.items():
            record[header] = cleaned[index] if index < len(cleaned) else ""
        parsed_rows.append(record)
    return parsed_rows
