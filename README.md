# Clothing store

The live site is https://apollonianascent-lgtm.github.io/clothing-store/.

Items live in `products.json`. Each item has a unique code, name, price, size, image path, a `sold` flag, and a `soldAt` timestamp (`null` when the item is not sold). Brand name, WhatsApp number, and Instagram handle are still placeholders (`BRAND NAME`, `PHONE`, `HANDLE`) until the real ones are added.

When an item is sold, the page shows an **Agotado** badge and disables the WhatsApp button. Exactly 3 hours after `soldAt`, the item disappears from the website. That timing is computed in the visitor's browser from their clock, and an open page checks again about every minute so the item hides without a reload. Sold items stay in `products.json` as a record; they are not deleted.

## Product codes

Every new item gets a unique code: a short type prefix, a hyphen, and a three-digit number.

| Prefix | Meaning     | Example  |
|--------|-------------|----------|
| CAM    | Camisas     | CAM-001  |
| PAN    | Pantalones  | PAN-001  |
| HOO    | Hoodies     | HOO-001  |
| VES    | Vestidos    | VES-001  |
| ACC    | Accesorios  | ACC-001  |

Keep items in `products.json` grouped by prefix, in number order, so the next free number is the one after the last item of that type. You can also run the inventory script below; it prints the next free code for each prefix. Nova assigns a new code whenever a new item is added, and that list can be passed to the saleswoman.

## Mark an item as sold

The easiest way, from this folder:

```bash
python3 mark-sold.py CAM-001
```

That sets `"sold": true` and `"soldAt"` to the current time in ISO 8601 with timezone, for example `2026-12-06T22:31:00-05:00`. Then commit and push to `main`. GitHub Pages rebuilds in about a minute, and the live card will show **Agotado**. Three hours later it leaves the page.

To undo a sale and put the item back on the site:

```bash
python3 mark-sold.py CAM-001 --undo
```

That sets `"sold": false` and `"soldAt": null`. Then commit and push again.

You can also edit `products.json` by hand: find the item by its code, set `"sold": true` and `"soldAt"` to the current time (with timezone), then save, commit, and push.

## Inventory list for the saleswoman

From this folder, run:

```bash
python3 list-inventory.py
```

It prints a plain-text list with these headings: **Código**, **Nombre**, **Talla**, **Precio**, **Estado** (`Disponible` or `Agotado`), **Vendido** (the sale time, or —), and **Visible** (`Sí` if the item still appears on the site, `No` if the 3 hours have passed), plus the next free code for each prefix.
