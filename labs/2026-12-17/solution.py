import csv
import io
import json
import re
import unicodedata


def solve(text: str) -> str:
    reader = csv.reader(io.StringIO(text, newline=""), strict=True)
    try:
        fields = next(reader, None)
        extra_record = next(reader, None)
    except csv.Error:
        return '{"error":"Invalid CSV"}'

    if extra_record is not None:
        return '{"error":"Expected one CSV header record"}'
    if not fields:
        return '{"error":"Missing CSV header"}'

    headers = []
    positions = {}
    for position, field in enumerate(fields, start=1):
        folded = unicodedata.normalize("NFKC", field).casefold()
        name = re.sub(r"[\W_]+", "_", folded).strip("_")
        if not name:
            name = f"column_{position}"
        headers.append(name)
        positions.setdefault(name, []).append(position)

    duplicates = {
        name: columns for name, columns in positions.items() if len(columns) > 1
    }
    return json.dumps(
        {"headers": headers, "duplicates": duplicates},
        ensure_ascii=False,
        separators=(",", ":"),
    )