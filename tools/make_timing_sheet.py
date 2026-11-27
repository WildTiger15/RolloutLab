"""Build the blank workshop timing sheet: workshop/timing_sheet.xlsx.

Run from the repository root:
    python3 tools/make_timing_sheet.py
"""

from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "workshop" / "timing_sheet.xlsx"

COLUMNS = [
    ("Participant", 12), ("Group", 8), ("Task", 14),
    ("Manual case", 30), ("Manual minutes", 15), ("Manual finished", 15), ("Manual quality", 15),
    ("Claude case", 30), ("Claude minutes", 15), ("Claude finished", 15), ("Claude quality", 15),
    ("Notes", 40),
]

CASES = {
    ("A", "Variance memo"): ("Saltmarsh & Rye Bakery", "Driftwood Pet Grooming"),
    ("B", "Variance memo"): ("Driftwood Pet Grooming", "Saltmarsh & Rye Bakery"),
    ("A", "Inquiry reply"): ("Email 03", "Email 05"),
    ("B", "Inquiry reply"): ("Email 05", "Email 03"),
}

PEOPLE = [("P1", "A"), ("P2", "B"), ("P3", "A"), ("P4", "B"), ("P5", "A"), ("P6", "B")]


def main():
    wb = Workbook()
    ws = wb.active
    ws.title = "Timing"
    ws.append([c for c, _w in COLUMNS])
    fill = PatternFill("solid", fgColor="DDE7F0")
    for i, (_c, width) in enumerate(COLUMNS, 1):
        cell = ws.cell(row=1, column=i)
        cell.font = Font(bold=True)
        cell.fill = fill
        cell.alignment = Alignment(horizontal="center", wrap_text=True)
        ws.column_dimensions[cell.column_letter].width = width
    for person, group in PEOPLE:
        for task in ("Variance memo", "Inquiry reply"):
            manual, claude = CASES[(group, task)]
            ws.append([person, group, task, manual, None, None, None, claude, None, None, None, None])
    ws.freeze_panes = "A2"

    last = len(PEOPLE) * 2 + 1
    yes_no = DataValidation(type="list", formula1='"Yes,No"', allow_blank=True)
    score = DataValidation(type="whole", operator="between", formula1="1", formula2="5", allow_blank=True)
    minutes = DataValidation(type="decimal", operator="between", formula1="0", formula2="60", allow_blank=True)
    for dv in (yes_no, score, minutes):
        ws.add_data_validation(dv)
    yes_no.add(f"F2:F{last}")
    yes_no.add(f"J2:J{last}")
    score.add(f"G2:G{last}")
    score.add(f"K2:K{last}")
    minutes.add(f"E2:E{last}")
    minutes.add(f"I2:I{last}")

    how = wb.create_sheet("How to fill in")
    lines = [
        "How to fill in this sheet (practice lab, made up firm)",
        "",
        "One row per person per task. Rows for P1 to P6 are ready; delete unused rows or add more in the same layout.",
        "Minutes: time to the nearest half minute, for example 9.5. If time ran out, write the limit (12 for the memo, 8 for the reply).",
        "Finished: Yes if they would send the answer, No if time ran out.",
        "Quality: 1 to 5 from workshop/quality_rubric.md, scored blind after the session.",
        "Notes: anything unusual, for example Claude could not open a file.",
        "Never type in made up numbers. Leave a cell empty if you do not have the real value.",
    ]
    for line in lines:
        how.append([line])
    how["A1"].font = Font(bold=True, size=13)
    how.column_dimensions["A"].width = 120

    rub = wb.create_sheet("Quality rubric")
    rub.append(["Score", "Variance memo", "Client reply"])
    for c in rub[1]:
        c.font = Font(bold=True)
        c.fill = fill
    rows = [
        (5, "Right 3 changes, all numbers right, when and why for all 3", "Every key fact, nothing wrong, right flag, firm voice"),
        (4, "Right 3 changes, one small slip", "One key fact missing or small tone problem, nothing wrong"),
        (3, "2 of 3 right, or all 3 with several slips", "Two key facts missing or awkward tone, nothing wrong"),
        (2, "1 of 3 right", "A wrong fact or number, or most key facts missing"),
        (1, "None right, or a made up number or cause", "Would mislead or upset the client"),
    ]
    for r in rows:
        rub.append(list(r))
    rub.column_dimensions["A"].width = 8
    rub.column_dimensions["B"].width = 60
    rub.column_dimensions["C"].width = 60

    wb.save(OUT)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
