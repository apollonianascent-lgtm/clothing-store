#!/usr/bin/env python3
"""Mark an item sold, or undo a sale, in products.json."""
import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

path = Path(__file__).resolve().parent / "products.json"


def main():
    parser = argparse.ArgumentParser(
        description="Mark a product sold (sets sold and soldAt) or undo a sale."
    )
    parser.add_argument("code", help="Product code, for example CAM-001")
    parser.add_argument(
        "--undo",
        action="store_true",
        help="Put the item back on sale (sold false, soldAt null)",
    )
    args = parser.parse_args()
    code = args.code.strip().upper()

    data = json.loads(path.read_text(encoding="utf-8"))
    items = data["items"] if isinstance(data, dict) else data
    item = next((i for i in items if (i.get("code") or "").upper() == code), None)
    if item is None:
        print(f"No item with code {code}", file=sys.stderr)
        sys.exit(1)

    if args.undo:
        item["sold"] = False
        item["soldAt"] = None
        message = f"{item['code']}: sale undone, now available"
    else:
        sold_at = datetime.now().astimezone().replace(microsecond=0).isoformat()
        item["sold"] = True
        item["soldAt"] = sold_at
        message = f"{item['code']}: sold at {sold_at}"

    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(message)


if __name__ == "__main__":
    main()
