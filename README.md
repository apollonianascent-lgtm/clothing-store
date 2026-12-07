# Clothing store

The live site is https://apollonianascent-lgtm.github.io/clothing-store/.

Items live in `products.json`. Each item has a unique code, name, price, size, image path, and a `sold` flag. The page reads that file and shows an **Agotado** badge (with the WhatsApp button disabled) when `sold` is `true`. Brand name, WhatsApp number, and Instagram handle are still placeholders (`BRAND NAME`, `PHONE`, `HANDLE`) until the real ones are added.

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

1. Open `products.json`.
2. Find the item by its code (for example `CAM-001`).
3. Change `"sold": false` to `"sold": true`.
4. Save, commit, and push to `main`. GitHub Pages rebuilds in about a minute, and the live card will show **Agotado**.

To put it back on sale, set `"sold"` to `false` and push again.

## Inventory list for the saleswoman

From this folder, run:

```bash
python3 list-inventory.py
```

It prints a plain-text list with these headings: **Código**, **Nombre**, **Talla**, **Precio**, **Estado** (`Disponible` or `Agotado`), plus the next free code for each prefix.
