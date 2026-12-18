# Spacing Token Table

Convert a whitespace or comma separated scale of nonnegative pixel values into a CSS spacing token table. Values may include a px suffix and up to four decimal places. Duplicate values are removed and sorted numerically. Rem values use a 16 pixel base. Invalid values return an error. Empty input returns only the table header.

## Run locally

Python 3.12, standard library only.

    python3 run.py --test
    python3 run.py < input.txt

## Input example

    0 4 8 16

## Expected output

    Token | Pixels | Rem
    --space-0 | 0px | 0rem
    --space-1 | 4px | 0.25rem
    --space-2 | 8px | 0.5rem
    --space-3 | 16px | 1rem

AI-assisted implementation. Uses text input only. Review before relying on results.
