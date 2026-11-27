"""Build the made up firm's budget vs actual spreadsheets and the variance answer key.

Everything here is invented. The spreadsheets and the answer key are made from
the same numbers in one run, so the key can never drift from the files.

Run from the repository root:
    python3 tools/make_firm.py
"""

import random
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent.parent
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
FULL_MONTHS = ["January", "February", "March", "April", "May", "June", "July",
               "August", "September", "October", "November", "December"]
YEAR = 2025
NOISE = 0.010          # normal month to month wobble, plus or minus 1 percent
SEPARATION = 0.40      # the 4th biggest change must be under 40% of the 3rd

FLAT = [1.0] * 12
LANDSCAPE = [0.3, 0.4, 0.8, 1.2, 1.4, 1.5, 1.5, 1.4, 1.2, 0.9, 0.5, 0.3]
FLORIST = [0.8, 1.6, 0.9, 1.0, 1.5, 1.1, 0.9, 0.9, 0.9, 0.9, 1.0, 1.4]
EVENTS = [0.3, 0.4, 0.6, 0.9, 1.4, 1.8, 1.7, 1.5, 1.2, 0.7, 0.4, 0.6]

R, E = "Revenue", "Expense"

# Each change: kind is one of
#   jump      a cost (or revenue) runs higher every month from a start month
#   missed    one month of revenue mostly did not come in
#   surge     revenue far above budget for one or more months
#   one_time  a single large bill in one month
CLIENTS = [
    {
        "slug": "saltmarsh_and_rye_bakery", "name": "Saltmarsh & Rye Bakery", "seed": 101,
        "lines": [
            ("Retail sales", R, 38000, FLAT), ("Wholesale sales", R, 14000, FLAT),
            ("Ingredients", E, 13500, FLAT), ("Packaging", E, 2200, FLAT),
            ("Wages", E, 17500, FLAT), ("Rent", E, 4800, FLAT),
            ("Utilities", E, 1900, FLAT), ("Repairs and maintenance", E, 450, FLAT),
            ("Marketing", E, 900, FLAT), ("Insurance", E, 650, FLAT),
        ],
        "changes": [
            {"kind": "jump", "line": "Ingredients", "start": 6, "pct": 0.32,
             "cause": "Butter and flour supplier raised prices from June (client notes)."},
            {"kind": "missed", "line": "Wholesale sales", "month": 3, "fraction": 0.10,
             "cause": "Main wholesale customer, Larchmont Lane Café, was closed for renovation in March (client notes)."},
            {"kind": "one_time", "line": "Repairs and maintenance", "month": 9, "amount": 9800,
             "cause": "Deck oven repair in September (client notes)."},
        ],
    },
    {
        "slug": "gullwing_landscaping", "name": "Gullwing Landscaping", "seed": 202,
        "lines": [
            ("Landscaping services", R, 42000, LANDSCAPE), ("Storm cleanup services", R, 3000, FLAT),
            ("Subcontractors", E, 6000, LANDSCAPE), ("Wages", E, 21000, LANDSCAPE),
            ("Fuel", E, 2600, FLAT), ("Small equipment", E, 600, FLAT),
            ("Vehicle insurance", E, 1100, FLAT), ("Marketing", E, 700, FLAT),
            ("Software", E, 350, FLAT), ("Office and yard rent", E, 2400, FLAT),
        ],
        "changes": [
            {"kind": "surge", "line": "Storm cleanup services", "months": [11], "pct": 7.0,
             "cause": "November windstorm brought a large amount of cleanup work (client notes)."},
            {"kind": "one_time", "line": "Small equipment", "month": 5, "amount": 14500,
             "cause": "New ride on mower bought in May (client notes)."},
            {"kind": "jump", "line": "Fuel", "start": 4, "pct": 0.45,
             "cause": "Second truck added to the fleet in April (client notes)."},
        ],
    },
    {
        "slug": "tidewater_thread_studio", "name": "Tidewater Thread Studio", "seed": 303,
        "lines": [
            ("Store sales", R, 22000, FLAT), ("Online sales", R, 16000, FLAT),
            ("Cost of goods sold", E, 11500, FLAT), ("Wages", E, 12000, FLAT),
            ("Rent", E, 3900, FLAT), ("Shipping", E, 1400, FLAT),
            ("Online advertising", E, 1800, FLAT), ("Software subscriptions", E, 420, FLAT),
            ("Bank and card fees", E, 780, FLAT), ("Insurance", E, 400, FLAT),
        ],
        "changes": [
            {"kind": "missed", "line": "Online sales", "month": 8, "fraction": 0.20,
             "cause": "Online shop was down from August 4 to August 26 because of a website hosting problem (client notes)."},
            {"kind": "one_time", "line": "Software subscriptions", "month": 2, "amount": 6200,
             "cause": "One time setup of the new point of sale system in February (client notes)."},
            {"kind": "jump", "line": "Online advertising", "start": 9, "pct": 0.70,
             "cause": "New autumn advertising campaign started in September (client notes)."},
        ],
    },
    {
        "slug": "brackenridge_physiotherapy", "name": "Brackenridge Physiotherapy", "seed": 404,
        "lines": [
            ("Treatment fees", R, 64000, FLAT), ("Product sales", R, 2500, FLAT),
            ("Practitioner wages", E, 34000, FLAT), ("Admin wages", E, 7500, FLAT),
            ("Rent", E, 6200, FLAT), ("Clinic supplies", E, 2100, FLAT),
            ("Software", E, 650, FLAT), ("Marketing", E, 1200, FLAT),
            ("Professional development", E, 500, FLAT), ("Insurance", E, 1300, FLAT),
        ],
        "changes": [
            {"kind": "missed", "line": "Treatment fees", "month": 7, "fraction": 0.60,
             "cause": "Two of five physiotherapists were away for most of July (client notes)."},
            {"kind": "jump", "line": "Clinic supplies", "start": 3, "pct": 0.60,
             "cause": "Not explained in the client file. A good memo says the cause is not known and suggests asking the clinic."},
            {"kind": "one_time", "line": "Professional development", "month": 10, "amount": 9400,
             "cause": "Team training course in October (client notes)."},
        ],
    },
    {
        "slug": "cormorant_coffee_roasters", "name": "Cormorant Coffee Roasters", "seed": 505,
        "lines": [
            ("Café sales", R, 31000, FLAT), ("Wholesale bean sales", R, 26000, FLAT),
            ("Green coffee beans", E, 14000, FLAT), ("Packaging", E, 2300, FLAT),
            ("Wages", E, 19000, FLAT), ("Rent", E, 5200, FLAT),
            ("Utilities", E, 1700, FLAT), ("Repairs and maintenance", E, 500, FLAT),
            ("Marketing", E, 800, FLAT), ("Insurance", E, 750, FLAT),
        ],
        "changes": [
            {"kind": "jump", "line": "Green coffee beans", "start": 7, "pct": 0.30,
             "cause": "Green bean supplier raised prices by about 30 percent from July (client notes)."},
            {"kind": "missed", "line": "Wholesale bean sales", "month": 10, "fraction": 0.25,
             "cause": "Grocery customer Islandfare Markets paused orders in October and restarted in November (client notes)."},
            {"kind": "one_time", "line": "Repairs and maintenance", "month": 4, "amount": 11200,
             "cause": "Roaster repair in April (client notes)."},
        ],
    },
    {
        "slug": "larkspur_property_care", "name": "Larkspur Property Care", "seed": 606,
        "lines": [
            ("Commercial cleaning", R, 36000, FLAT), ("Residential cleaning", R, 18000, FLAT),
            ("Wages", E, 31000, FLAT), ("Cleaning supplies", E, 2400, FLAT),
            ("Vehicle costs", E, 2100, FLAT), ("Equipment", E, 300, FLAT),
            ("Insurance", E, 900, FLAT), ("Software", E, 380, FLAT),
            ("Marketing", E, 600, FLAT), ("Office rent", E, 1500, FLAT),
        ],
        "changes": [
            {"kind": "surge", "line": "Commercial cleaning", "months": [9, 10, 11, 12], "pct": 0.40,
             "cause": "New office building contract started in September (client notes). This is a good change: revenue above budget."},
            {"kind": "jump", "line": "Wages", "start": 9, "pct": 0.30,
             "cause": "Four cleaners hired in September for the new contract (client notes)."},
            {"kind": "one_time", "line": "Equipment", "month": 8, "amount": 8900,
             "cause": "Two floor scrubbers bought in August for the new contract (client notes)."},
        ],
    },
    {
        "slug": "driftwood_pet_grooming", "name": "Driftwood Pet Grooming", "seed": 707,
        "lines": [
            ("Grooming services", R, 28000, FLAT), ("Retail products", R, 3200, FLAT),
            ("Grooming supplies", E, 2600, FLAT), ("Wages", E, 14500, FLAT),
            ("Rent", E, 3600, FLAT), ("Utilities", E, 900, FLAT),
            ("Repairs and maintenance", E, 300, FLAT), ("Marketing", E, 650, FLAT),
            ("Software", E, 280, FLAT), ("Insurance", E, 500, FLAT),
        ],
        "changes": [
            {"kind": "missed", "line": "Grooming services", "month": 10, "fraction": 0.45,
             "cause": "Shop closed October 6 to October 19 while the floor was replaced (client notes)."},
            {"kind": "jump", "line": "Grooming supplies", "start": 2, "pct": 0.45,
             "cause": "Switched to a more expensive line of shampoos and conditioners in February (client notes)."},
            {"kind": "one_time", "line": "Repairs and maintenance", "month": 10, "amount": 10500,
             "cause": "New waterproof floor installed in October (client notes)."},
        ],
    },
    {
        "slug": "kelpie_marine_repair", "name": "Kelpie Marine Repair", "seed": 808,
        "lines": [
            ("Repair services", R, 46000, FLAT), ("Parts sales", R, 12000, FLAT),
            ("Parts and materials", E, 15000, FLAT), ("Wages", E, 22000, FLAT),
            ("Shop rent", E, 4500, FLAT), ("Tools and equipment", E, 400, FLAT),
            ("Vehicle costs", E, 1300, FLAT), ("Insurance", E, 1400, FLAT),
            ("Software", E, 300, FLAT), ("Marketing", E, 500, FLAT),
        ],
        "changes": [
            {"kind": "missed", "line": "Repair services", "month": 1, "fraction": 0.35,
             "cause": "Boat hoist was broken for most of January, so few boats could come in (client notes)."},
            {"kind": "jump", "line": "Parts and materials", "start": 6, "pct": 0.20,
             "cause": "Main parts supplier closed in May; the new supplier charges more from June (client notes)."},
            {"kind": "one_time", "line": "Tools and equipment", "month": 5, "amount": 12400,
             "cause": "New engine diagnostic scanner bought in May (client notes)."},
        ],
    },
    {
        "slug": "wren_and_willow_florist", "name": "Wren & Willow Florist", "seed": 909,
        "lines": [
            ("Shop sales", R, 21000, FLORIST), ("Event and wedding flowers", R, 9000, EVENTS),
            ("Fresh flowers and stock", E, 9500, FLORIST), ("Wages", E, 11000, FLAT),
            ("Rent", E, 3300, FLAT), ("Delivery costs", E, 1600, FLAT),
            ("Utilities", E, 1100, FLAT), ("Repairs and maintenance", E, 250, FLAT),
            ("Marketing", E, 700, FLAT), ("Insurance", E, 420, FLAT),
        ],
        "changes": [
            {"kind": "missed", "line": "Event and wedding flowers", "month": 6, "fraction": 0.15,
             "cause": "Two large June weddings moved to 2026 (client notes)."},
            {"kind": "one_time", "line": "Repairs and maintenance", "month": 3, "amount": 9600,
             "cause": "Walk in cooler compressor replaced in March (client notes)."},
            {"kind": "jump", "line": "Delivery costs", "start": 7, "pct": 0.75,
             "cause": "Not explained in the client file. A good memo says the cause is not known and suggests asking the client."},
        ],
    },
]


def r10(x):
    return int(round(x / 10.0)) * 10


def build_client(c):
    rng = random.Random(c["seed"])
    budget, actual = {}, {}
    for name, _kind, base, season in c["lines"]:
        b = [r10(base * s) for s in season]
        budget[name] = b
        actual[name] = [int(round(v * (1 + rng.uniform(-NOISE, NOISE)))) for v in b]
    for ch in c["changes"]:
        b, a = budget[ch["line"]], actual[ch["line"]]
        if ch["kind"] == "jump":
            for m in range(ch["start"] - 1, 12):
                a[m] = int(round(b[m] * (1 + ch["pct"]) * (1 + rng.uniform(-NOISE, NOISE))))
        elif ch["kind"] == "missed":
            m = ch["month"] - 1
            a[m] = int(round(b[m] * ch["fraction"]))
        elif ch["kind"] == "surge":
            for mo in ch["months"]:
                m = mo - 1
                a[m] = int(round(b[m] * (1 + ch["pct"]) * (1 + rng.uniform(-NOISE, NOISE))))
        elif ch["kind"] == "one_time":
            m = ch["month"] - 1
            a[m] = b[m] + ch["amount"]
    return budget, actual


def write_sheet(ws, title, c, data):
    ws.append([title])
    ws["A1"].font = Font(bold=True, size=13)
    ws.append(["All amounts in Canadian dollars. Made up data for a practice lab."])
    ws["A2"].font = Font(italic=True, color="666666")
    ws.append([])
    header = ["Line item", "Type"] + MONTHS + ["Full year"]
    ws.append(header)
    fill = PatternFill("solid", fgColor="DDE7F0")
    for col in range(1, len(header) + 1):
        cell = ws.cell(row=4, column=col)
        cell.font = Font(bold=True)
        cell.fill = fill
        cell.alignment = Alignment(horizontal="center")
    for name, kind, _base, _season in c["lines"]:
        vals = data[name]
        ws.append([name, kind] + vals + [sum(vals)])
    for row in ws.iter_rows(min_row=5, min_col=3, max_col=15):
        for cell in row:
            cell.number_format = "#,##0"
    ws.column_dimensions["A"].width = 28
    ws.column_dimensions["B"].width = 10
    for col in range(3, 16):
        ws.column_dimensions[get_column_letter(col)].width = 10
    ws.freeze_panes = "C5"


def describe_when(ch):
    if ch["kind"] == "jump":
        return f"Higher every month from {FULL_MONTHS[ch['start'] - 1]} to December"
    if ch["kind"] == "missed":
        return f"Mostly missing in {FULL_MONTHS[ch['month'] - 1]}"
    if ch["kind"] == "surge":
        ms = [FULL_MONTHS[m - 1] for m in ch["months"]]
        return "Far above budget in " + (ms[0] if len(ms) == 1 else f"{ms[0]} to {ms[-1]}")
    return f"One large bill in {FULL_MONTHS[ch['month'] - 1]}"


def money(x):
    return f"${x:,.0f}" if x >= 0 else f"minus ${-x:,.0f}"


def main():
    key = [
        "# Answer key: variance memo",
        "",
        "Made up data for a practice lab. Generated by `tools/make_firm.py` from the same numbers as the spreadsheets. Do not put this folder in Google Drive.",
        "",
        "**Rule used:** the 3 biggest changes are the 3 line items with the largest full year difference between actual and budget, in dollars, whichever direction. A good memo names all 3, gives the numbers, says when it happened, and gives the cause from the client notes, or says the cause is not known.",
        "",
        "**Unfavourable** means it hurt profit (revenue below budget, or a cost above budget). **Favourable** means it helped profit.",
        "",
    ]
    for c in CLIENTS:
        budget, actual = build_client(c)
        wb = Workbook()
        ws_b = wb.active
        ws_b.title = "Budget"
        write_sheet(ws_b, f"{c['name']}: budget for {YEAR}", c, budget)
        ws_a = wb.create_sheet("Actual")
        write_sheet(ws_a, f"{c['name']}: actual results for {YEAR}", c, actual)
        out = ROOT / "firm" / "clients" / c["slug"]
        out.mkdir(parents=True, exist_ok=True)
        wb.save(out / "budget_vs_actual.xlsx")

        kinds = {name: kind for name, kind, _b, _s in c["lines"]}
        diffs = {name: sum(actual[name]) - sum(budget[name]) for name in budget}
        ranked = sorted(diffs, key=lambda n: abs(diffs[n]), reverse=True)
        expected = {ch["line"] for ch in c["changes"]}
        assert set(ranked[:3]) == expected, (c["name"], ranked[:4])
        assert abs(diffs[ranked[3]]) < SEPARATION * abs(diffs[ranked[2]]), (c["name"], diffs[ranked[2]], diffs[ranked[3]])

        by_line = {ch["line"]: ch for ch in c["changes"]}
        key += [f"## {c['name']}", "",
                f"File: `firm/clients/{c['slug']}/budget_vs_actual.xlsx`", "",
                "| Rank | Line item | Full year budget | Full year actual | Difference | Percent | Effect | When |",
                "|---|---|---|---|---|---|---|---|"]
        for i, name in enumerate(ranked[:3], 1):
            b, a, d = sum(budget[name]), sum(actual[name]), diffs[name]
            fav = (d > 0) == (kinds[name] == R)
            key.append(f"| {i} | {name} | {money(b)} | {money(a)} | {'+' if d > 0 else ''}{d:,.0f} | {d / b * 100:+.0f}% | {'Favourable' if fav else 'Unfavourable'} | {describe_when(by_line[name])} |")
        key.append("")
        for i, name in enumerate(ranked[:3], 1):
            ch = by_line[name]
            if ch["kind"] in ("missed", "one_time"):
                m = ch["month"] - 1
                detail = f"{FULL_MONTHS[m]}: budget {money(budget[name][m])}, actual {money(actual[name][m])}."
            elif ch["kind"] == "surge":
                parts = [f"{FULL_MONTHS[mo - 1]} budget {money(budget[name][mo - 1])}, actual {money(actual[name][mo - 1])}" for mo in ch["months"]]
                detail = "; ".join(parts) + "."
            else:
                s = ch["start"] - 1
                before = f"{FULL_MONTHS[s - 1]} actual {money(actual[name][s - 1])}" if s > 0 else ""
                detail = f"Budget {money(budget[name][s])} a month. {before + ', then ' if before else ''}{FULL_MONTHS[s]} actual {money(actual[name][s])}."
            key.append(f"{i}. **{name}.** {detail} Cause: {ch['cause']}")
        fourth = ranked[3]
        key += ["", f"Next biggest difference, for checking: {fourth}, {diffs[fourth]:+,.0f}. This is small, so it should not be in the top 3.", ""]
        print(f"{c['name']}: " + ", ".join(f"{n} {diffs[n]:+,}" for n in ranked[:4]))

    (ROOT / "answer_keys" / "variance_memo_key.md").write_text("\n".join(key))


if __name__ == "__main__":
    main()
