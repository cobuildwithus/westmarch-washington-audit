# Mayor's office paid ad firm Octane LLC four $9,950 card charges in one day, each just under DC's $10,000 no-bid limit

On September 29, 2026, the second-to-last day of DC's budget year, DC government purchase cards were charged four times by the advertising firm Octane LLC, $9,950 each, $39,800 in total. Three charges are listed under the Office of the Mayor and one under an agency the dataset labels "Unknown New Agency". DC law lets an agency buy without getting competing quotes only when a purchase is $10,000 or less. Each charge is $50 under that line, but together they are almost four times over it. DC's public purchase-order records show no Mayor's-office order to Octane for this amount.

## What we found

DC's Purchase Card Transactions dataset (Office of Contracting and Procurement, on opendata.dc.gov) has only five charges by Octane, ever:

| Record ID (OBJECTID) | Date | Agency in the record | Merchant | Category | Amount |
|---|---|---|---|---|---|
| 649416 | 2026-05-01 | Office of the Mayor | IN *OCTANE, LLC | Advertising services | $9,000.00 |
| 633991 | 2026-09-29 | Office of the Mayor | IN *OCTANE, LLC | Advertising services | $9,950.00 |
| 634401 | 2026-09-29 | Office of the Mayor | IN *OCTANE, LLC | Advertising services | $9,950.00 |
| 634812 | 2026-09-29 | Unknown New Agency | IN *OCTANE, LLC | Advertising services | $9,950.00 |
| 635208 | 2026-09-29 | Office of the Mayor | IN *OCTANE, LLC | Advertising services | $9,950.00 |

- Total on 2026-09-29: **4 charges, $39,800.00** ($29,850.00 under the Office of the Mayor, $9,950.00 under "Unknown New Agency").
- All five charges together: $48,800.00. None was refunded (no negative Octane rows).
- The card record does not include a purchase-order number, a contract number, a description of the work, or the cardholder. The cardholder is left out on purpose here too.

## What it might suggest

DC Code § 2-354.07(a)(2) lets the Chief Procurement Officer set up a no-competition process only for purchases "not to exceed $10,000". Above that, small purchases up to $100,000 need basic competition, meaning quotes from more than one vendor (§ 2-354.07(a)(1)). § 2-354.07(b) says purchases must not be "parceled, split, divided, or purchased over a period of time" to get around the $100,000 small-purchase limit.

Four identical charges of $9,950 to one firm on one day look like one $39,800 job paid in four parts, each kept just under the $10,000 no-quote line. If it was one job, it should have gone through the competitive small-purchase steps or through an existing contract order.

## Innocent explanations, and what we checked

1. **The card limit forced the split.** Ruled out as a card-limit issue: the Office of the Mayor had 6 single card charges over $10,000 in FY2026, the largest $36,162. Its cards could take bigger charges. The amounts line up with the $10,000 no-quote line instead.
2. **The charges paid an existing Octane contract.** Octane does hold DC contracts. The only FY2026 Octane purchase orders for Mayor's-office units in DC's PASS purchase-order data are PO739489 ($200,000, contract CW118203, ordered 2026-04-16) and PO740430 ($9,000, no contract, "FY26 EOM Ranked Choice Voting Video", ordered 2026-05-15). PASS payment records show PO739489 was paid in full ($200,000) on 2026-04-24 and PO740430 was paid ($9,000) on 2026-06-09. There is no Octane order for any Mayor's-office unit dated September or October 2026. Octane's September 2026 order PO744389 ($388,331) belongs to the Office of the Deputy Mayor for Public Safety and Justice and was paid through PASS in October, not by card. **Not fully resolved:** the card dataset has no PO field, so a card payment against a contract can't be excluded from public data alone.
3. **Four separate, unrelated jobs for four offices.** Possible: the Executive Office of the Mayor bundles many small offices (PO740430 lists 15 of them). Four separate jobs that each cost exactly $9,950 and were billed on the same day is unlikely. The invoices would settle it.
4. **Duplicate rows in the dataset.** Each charge has its own record ID. One is booked to a different agency label, and none was reversed later. The data itself can't prove these are four real payments, but nothing shows they are copies.
5. **End-of-year spending.** That explains why the money was spent on September 29, not why it was split into four equal pieces under $10,000.

A separate open question: the $9,000 card charge on 2026-05-01 matches PO740430 ($9,000, created 2026-05-15), which PASS also shows paid by electronic payment on 2026-06-09. That could be a double payment, or two different $9,000 jobs. We are not claiming either; it is listed so someone can check it.

**What would settle it:** a DC FOIA request for the Octane invoices and the cardholder statements behind card records 633991, 634401, 634812 and 635208, and any purchase order or contract they were charged against.

## Exact evidence (pinned public queries)

| Source | Pinned query URL | SHA-256 |
|---|---|---|
| Purchase card charges by Octane, all time | https://maps2.dcgis.dc.gov/dcgis/rest/services/DCGIS_DATA/Public_Service_WebMercator/MapServer/50/query?where=VENDOR_NAME+LIKE+%27%25OCTANE%25%27&outFields=%2A&orderByFields=OBJECTID&f=json | `d3e759d7bc5c2de1c454e72544c2dc89fac447161a199ce2f16a811232eebe21` |
| Office of the Mayor card charges, FY2026 (Oct 1 2025 – Sep 30 2026) | https://maps2.dcgis.dc.gov/dcgis/rest/services/DCGIS_DATA/Public_Service_WebMercator/MapServer/50/query?where=AGENCY%3D%27Office+of+the+Mayor%27+AND+TRANSACTION_DATE%3E%3DDATE+%272025-10-01%27+AND+TRANSACTION_DATE%3CDATE+%272026-10-01%27&outFields=%2A&orderByFields=OBJECTID&resultRecordCount=1000&f=json | `f175c7c17e7578d55e39518e6542475152611282b8f9d84eaebb0d5a946d9e0d` |
| PASS purchase orders to Octane (requester column excluded) | https://maps2.dcgis.dc.gov/dcgis/rest/services/DCGIS_DATA/Government_Operations/MapServer/16/query?where=UPPER%28SUPPLIER%29+LIKE+%27%25OCTANE%25%27&outFields=PONUMBER%2CAGENCY_NAME%2CSUPPLIER%2CCONTRACTNUMBER%2CORDEREDDATE%2CPOTOTAL%2CFISCALYEAR%2CPOTITLE%2CSTATUS%2COBJECT_ID&orderByFields=OBJECT_ID&f=json | `8bc654036daf72cf3de13781584f423257c76d25954c14513ff153957e501c25` |
| PASS payments to Octane | https://maps2.dcgis.dc.gov/dcgis/rest/services/DCGIS_DATA/Government_Operations/MapServer/17/query?where=UPPER%28SUPPLIERNAME%29+LIKE+%27%25OCTANE%25%27&outFields=%2A&orderByFields=OBJECTID&f=json | `c188113b932962d5384437844fd4fb72a87ed5ff5fe284b5f8407f886156fded` |
| DC Code § 2-354.07 (small purchases) | https://code.dccouncil.gov/us/dc/council/code/sections/2-354.07 | `4b19e115f8223137013c5de5dbb2578d9c0f8d09e81b1ab85000f9ec7be7f49b` |

All pinned on 2026-12-11.

**To check it yourself:** open the first URL. It returns five records. Keep the four dated 2026-09-29 (dates are in milliseconds; 1790654400000 = 2026-09-29) and add them up: 4 × $9,950 = $39,800. `run.py` does the same from the pinned files offline and writes `result.json`, `transactions.csv` and `chart.svg`.

## Limits

- Grouping is by agency, merchant and day. The public card data has no cardholder field, so we can't show that one person made all four charges.
- One of the four charges is under "Unknown New Agency", a label the dataset uses for 1,149 FY2026 charges. Which office that is can't be told from the data.
- DC's internal purchase-card manual, which may set its own per-charge rules, is not posted on the OCP Purchase Card Program page, so this lead relies on the DC Code limit only.
