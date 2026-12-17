# CSV Header Check

Accepts one comma-delimited CSV header record with standard double-quote escaping and an optional final newline. Returns compact JSON with normalized headers in input order and duplicate names mapped to their 1-based column positions. Normalization applies Unicode NFKC and case folding, replaces runs of non-alphanumeric characters with underscores, and trims leading and trailing underscores. Empty normalized names become column_N, where N is the column position. Duplicate checks include these generated names. Missing headers, malformed CSV, and extra records return a JSON error.

## Run locally

Python 3.12, standard library only.

    python3 run.py --test
    python3 run.py < input.txt

## Input example

     Plot ID ,plot-id,Soil pH

## Expected output

    {"headers":["plot_id","plot_id","soil_ph"],"duplicates":{"plot_id":[1,2]}}

AI-assisted implementation. Uses text input only. Review before relying on results.
