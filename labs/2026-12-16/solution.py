"""Compare two CSV exports of order totals without using floating-point money."""
import csv
import io
from decimal import Decimal, InvalidOperation

def solve(text: str) -> str:
    """Input: sales and payouts separated by one blank line. Report only differences."""
    chunks = text.replace("\r\n", "\n").strip().split("\n\n")
    if len(chunks) != 2:
        return "ERROR: expected two tables"

    def read(block):
        reader = csv.reader(io.StringIO(block), strict=True)
        if next(reader, None) != ["order_id", "amount"]:
            raise ValueError("invalid header")
        totals = {}
        for row in reader:
            if len(row) != 2:
                raise ValueError("invalid row")
            key, raw = (x.strip() for x in row)
            if not key or not key[0].isalnum() or not all(x.isalnum() or x in "-_" for x in key):
                raise ValueError("invalid order")
            if len(raw)>20 or raw.count(".")>1 or not raw.removeprefix("-").replace(".", "", 1).isdigit():
                raise ValueError("invalid amount")
            value = Decimal(raw)
            if value.as_tuple().exponent < -2:
                raise ValueError("invalid amount")
            totals[key] = totals.get(key, Decimal(0)) + value
        return totals

    try:
        sales, paid = (read(block) for block in chunks)
    except (csv.Error, ValueError, InvalidOperation):
        return "ERROR: invalid CSV or amount"
    lines = ["order_id,status,sales,payout,delta"]
    for key in sorted(set(sales) | set(paid)):
        a, b = sales.get(key, Decimal(0)), paid.get(key, Decimal(0))
        if key not in paid:
            status = "missing_payout"
        elif key not in sales:
            status = "missing_sale"
        elif a != b:
            status = "mismatch"
        else:
            continue
        lines.append(f"{key},{status},{a:.2f},{b:.2f},{a-b:.2f}")
    return "\n".join(lines)
