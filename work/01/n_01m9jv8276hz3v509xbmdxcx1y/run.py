import csv
import html
import json
import re
from datetime import datetime, timezone
from pathlib import Path

NO_BID_LIMIT = 10000
SPLIT_DAY = "2026-09-29"
MAYOR_OFFICE_PREFIXES = ("Mayor's Office", "Executive Office of the Mayor", "Office of the Senior Advisor",
                         "Office of Federal and Regional Affairs", "Office of Policy and Legislative Affairs",
                         "Office of Gun Violence Prevention")

manifest = json.loads(Path("/inputs/manifest.json").read_text())


def load(fragment):
    for item in manifest:
        if fragment in item["canonicalId"]:
            return Path(item["path"]).read_bytes()
    raise SystemExit("missing pinned input: " + fragment)


def features(fragment):
    data = json.loads(load(fragment))
    if data.get("exceededTransferLimit"):
        raise SystemExit("query result truncated: " + fragment)
    return [f["attributes"] for f in data["features"]]


def day(ms):
    return datetime.fromtimestamp(ms / 1000, timezone.utc).strftime("%Y-%m-%d") if ms else None


card = features("MapServer/50/query?where=VENDOR_NAME")
mayor_fy26 = features("MapServer/50/query?where=AGENCY")
pos = features("MapServer/16/query")
payments = features("MapServer/17/query")
law = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", load("2-354.07").decode("utf-8", "replace"))))

card_rows = sorted(({"objectid": r["OBJECTID"], "date": day(r["TRANSACTION_DATE"]), "agency": r["AGENCY"],
                     "merchant": r["VENDOR_NAME"], "merchant_category": r["MCC_DESCRIPTION"],
                     "amount_usd": r["TRANSACTION_AMOUNT"]} for r in card), key=lambda r: (r["date"], r["objectid"]))
split = [r for r in card_rows if r["date"] == SPLIT_DAY]
split_mayor = [r for r in split if r["agency"] == "Office of the Mayor"]

mayor_amounts = [r["TRANSACTION_AMOUNT"] for r in mayor_fy26]

fy26_mayor_pos = sorted({(p["PONUMBER"], day(p["ORDEREDDATE"]), p["POTOTAL"], p["CONTRACTNUMBER"], p["POTITLE"])
                         for p in pos if str(p.get("FISCALYEAR")) == "2026"
                         and (p.get("AGENCY_NAME") or "").startswith(MAYOR_OFFICE_PREFIXES)})
po_numbers_fy26_mayor = {p[0] for p in fy26_mayor_pos}
mayor_po_payments = sorted({(p["PONUMBER"], day(p["PAYMENTDATE"]), p["PAYMENTAMOUNT"]) for p in payments
                            if p["PONUMBER"] in po_numbers_fy26_mayor})
pos_ordered_sep_oct_2026_mayor = [p for p in fy26_mayor_pos if p[1] and "2026-09-01" <= p[1] <= "2026-10-31"]

result = {
    "claimedState": "supported",
    "merchant": "IN *OCTANE, LLC (Octane LLC in DC purchase-order records)",
    "split_day": SPLIT_DAY,
    "split_day_charges": len(split),
    "split_day_total_usd": round(sum(r["amount_usd"] for r in split), 2),
    "split_day_charges_office_of_the_mayor": len(split_mayor),
    "split_day_total_office_of_the_mayor_usd": round(sum(r["amount_usd"] for r in split_mayor), 2),
    "split_day_all_under_no_bid_limit": all(r["amount_usd"] < NO_BID_LIMIT for r in split),
    "split_day_objectids": [r["objectid"] for r in split],
    "all_time_octane_card_charges": len(card_rows),
    "all_time_octane_card_total_usd": round(sum(r["amount_usd"] for r in card_rows), 2),
    "octane_card_refunds": sum(1 for r in card_rows if r["amount_usd"] < 0),
    "law_text_has_10000_no_bid_cap": "not to exceed $10,000" in law,
    "law_text_has_split_ban": "parceled, split, divided" in law,
    "mayor_fy26_card_charges": len(mayor_amounts),
    "mayor_fy26_card_total_usd": round(sum(mayor_amounts), 2),
    "mayor_fy26_largest_single_card_charge_usd": max(mayor_amounts),
    "mayor_fy26_card_charges_over_10000": sum(1 for a in mayor_amounts if a > NO_BID_LIMIT),
    "octane_fy26_purchase_orders_mayor_offices": [
        {"po": p[0], "ordered": p[1], "total_usd": p[2], "contract": p[3], "title": p[4]} for p in fy26_mayor_pos],
    "octane_fy26_mayor_po_payments": [{"po": p[0], "paid": p[1], "amount_usd": p[2]} for p in mayor_po_payments],
    "octane_mayor_pos_ordered_sep_oct_2026": len(pos_ordered_sep_oct_2026_mayor),
}
Path("/out/result.json").write_text(json.dumps(result, indent=2))

with open("/out/transactions.csv", "w", newline="") as stream:
    writer = csv.DictWriter(stream, fieldnames=list(card_rows[0]))
    writer.writeheader()
    writer.writerows(card_rows)

width, height, left, bottom, top = 640, 320, 70, 270, 30
bar = 80
scale = (bottom - top) / 11000
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" font-family="sans-serif" font-size="12">',
         f'<rect width="{width}" height="{height}" fill="#ffffff"/>',
         f'<text x="{left}" y="18" font-size="14" fill="#111">Every DC purchase-card charge to Octane LLC</text>']
for i, r in enumerate(card_rows):
    x = left + 20 + i * (bar + 22)
    h = r["amount_usd"] * scale
    color = "#c0392b" if r["date"] == SPLIT_DAY else "#7f8c8d"
    parts.append(f'<rect x="{x}" y="{bottom - h:.1f}" width="{bar}" height="{h:.1f}" fill="{color}"/>')
    parts.append(f'<text x="{x + bar / 2}" y="{bottom - h - 6:.1f}" text-anchor="middle" fill="#111">${r["amount_usd"]:,.0f}</text>')
    parts.append(f'<text x="{x + bar / 2}" y="{bottom + 16}" text-anchor="middle" fill="#111">{r["date"]}</text>')
limit_y = bottom - NO_BID_LIMIT * scale
parts.append(f'<line x1="{left}" x2="{width - 10}" y1="{limit_y:.1f}" y2="{limit_y:.1f}" stroke="#111" stroke-dasharray="6 4"/>')
parts.append(f'<text x="{width - 12}" y="{limit_y - 6:.1f}" text-anchor="end" fill="#111">$10,000 no-bid limit</text>')
parts.append(f'<line x1="{left}" x2="{width - 10}" y1="{bottom}" y2="{bottom}" stroke="#111"/>')
parts.append('</svg>')
Path("/out/chart.svg").write_text("\n".join(parts))
print(json.dumps({k: result[k] for k in ("split_day_charges", "split_day_total_usd", "all_time_octane_card_charges")}))
