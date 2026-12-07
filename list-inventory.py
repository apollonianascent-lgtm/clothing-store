#!/usr/bin/env python3
"""Print a plain-text inventory list from products.json."""
import json
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path

HIDE_AFTER = timedelta(hours=3)
path = Path(__file__).resolve().parent / "products.json"
data = json.loads(path.read_text(encoding="utf-8"))
items = data["items"] if isinstance(data, dict) else data
now = datetime.now().astimezone()


def parse_sold_at(value):
    if not value:
        return None
    try:
        sold_at = datetime.fromisoformat(value)
    except ValueError:
        return None
    if sold_at.tzinfo is None:
        sold_at = sold_at.replace(tzinfo=now.tzinfo)
    return sold_at


def is_visible(item):
    if not item.get("sold"):
        return True
    sold_at = parse_sold_at(item.get("soldAt"))
    if sold_at is None:
        return True
    return now < sold_at + HIDE_AFTER


headers = ("Código", "Nombre", "Talla", "Precio", "Estado", "Vendido", "Visible")
rows = []
for item in items:
    sold_at = item.get("soldAt") or "—"
    rows.append((
        item.get("code", ""),
        item.get("name", ""),
        item.get("size", ""),
        item.get("price", ""),
        "Agotado" if item.get("sold") else "Disponible",
        sold_at,
        "Sí" if is_visible(item) else "No",
    ))

widths = [len(h) for h in headers]
for row in rows:
    for i, cell in enumerate(row):
        widths[i] = max(widths[i], len(str(cell)))


def fmt(row):
    return "  ".join(str(cell).ljust(widths[i]) for i, cell in enumerate(row))


print(fmt(headers))
print("  ".join("-" * w for w in widths))
for row in rows:
    print(fmt(row))

# Next free code per prefix, so new items are easy to number.
highest = defaultdict(int)
for item in items:
    code = item.get("code") or ""
    if "-" not in code:
        continue
    prefix, _, number = code.partition("-")
    if number.isdigit():
        highest[prefix] = max(highest[prefix], int(number))

print()
print("Siguiente código libre:")
known = ("CAM", "PAN", "HOO", "VES", "ACC")
prefixes = list(dict.fromkeys([*known, *sorted(highest)]))
for prefix in prefixes:
    nxt = highest[prefix] + 1
    print(f"  {prefix}: {prefix}-{nxt:03d}")
