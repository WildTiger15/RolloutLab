"""Read the workshop timing sheet and write the numbers into results/results.md.

Only real data from workshop/timing_sheet.xlsx is used. Rows without both a
manual time and a Claude time are left out of the comparison and counted.

Run from the repository root:
    python3 results/analyze.py
    python3 results/analyze.py path/to/timing_sheet.xlsx   (to use another copy)
    python3 results/analyze.py path/to/timing_sheet.xlsx --no-write   (print only)
"""

import statistics
import sys
from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parent.parent
SHEET = ROOT / "workshop" / "timing_sheet.xlsx"
RESULTS = ROOT / "results" / "results.md"
START = "<!-- AUTO START: written by results/analyze.py, do not edit by hand -->"
END = "<!-- AUTO END -->"
TASKS = ["Variance memo", "Inquiry reply"]


def num(v):
    if v is None or (isinstance(v, str) and not v.strip()):
        return None
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def load(path):
    ws = load_workbook(path, data_only=True)["Timing"]
    header = [c.value for c in ws[1]]
    rows = []
    for values in ws.iter_rows(min_row=2, values_only=True):
        r = dict(zip(header, values))
        if not r.get("Participant"):
            continue
        rows.append({
            "person": str(r["Participant"]).strip(),
            "group": str(r.get("Group") or "").strip(),
            "task": str(r.get("Task") or "").strip(),
            "m_min": num(r.get("Manual minutes")),
            "c_min": num(r.get("Claude minutes")),
            "m_q": num(r.get("Manual quality")),
            "c_q": num(r.get("Claude quality")),
            "m_done": str(r.get("Manual finished") or "").strip().lower(),
            "c_done": str(r.get("Claude finished") or "").strip().lower(),
        })
    return rows


def fmt(x, unit=""):
    return "n/a" if x is None else f"{x:.1f}{unit}"


def mean(xs):
    return statistics.mean(xs) if xs else None


def median(xs):
    return statistics.median(xs) if xs else None


def summarize(rows):
    paired = [r for r in rows if r["m_min"] is not None and r["c_min"] is not None]
    people = sorted({r["person"] for r in paired})
    out = {"people": people, "skipped": len(rows) - len(paired), "tasks": {}}
    for task in TASKS:
        t = [r for r in paired if r["task"] == task]
        m = [r["m_min"] for r in t]
        c = [r["c_min"] for r in t]
        mq = [r["m_q"] for r in t if r["m_q"] is not None]
        cq = [r["c_q"] for r in t if r["c_q"] is not None]
        groups = {}
        for g in sorted({r["group"] for r in t}):
            gt = [r for r in t if r["group"] == g]
            groups[g] = (len(gt), mean([r["m_min"] for r in gt]), mean([r["c_min"] for r in gt]))
        out["tasks"][task] = {
            "n": len(t),
            "m_mean": mean(m), "m_med": median(m),
            "c_mean": mean(c), "c_med": median(c),
            "faster": sum(1 for r in t if r["c_min"] < r["m_min"]),
            "mq": mean(mq), "cq": mean(cq), "nq": min(len(mq), len(cq)),
            "m_unfinished": sum(1 for r in t if r["m_done"] == "no"),
            "c_unfinished": sum(1 for r in t if r["c_done"] == "no"),
            "groups": groups,
        }
    return out


def report(s):
    n = len(s["people"])
    if n == 0:
        return ("No workshop data yet. Fill in `workshop/timing_sheet.xlsx` after the session "
                "and run `python3 results/analyze.py` again.")
    lines = [
        f"**People who took part: {n}.** This is a very small sample. Treat these numbers as an early signal, not proof.",
        "",
        "| Task | People | By hand: average | By hand: median | With Claude: average | With Claude: median | Average time saved | Faster with Claude | Quality by hand (1 to 5) | Quality with Claude (1 to 5) |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for task, t in s["tasks"].items():
        if t["n"] == 0:
            lines.append(f"| {task} | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a |")
            continue
        saved = t["m_mean"] - t["c_mean"]
        pct = saved / t["m_mean"] * 100 if t["m_mean"] else 0
        lines.append(
            f"| {task} | {t['n']} | {fmt(t['m_mean'], ' min')} | {fmt(t['m_med'], ' min')} | "
            f"{fmt(t['c_mean'], ' min')} | {fmt(t['c_med'], ' min')} | {saved:.1f} min ({pct:.0f}%) | "
            f"{t['faster']} of {t['n']} | {fmt(t['mq'])} | {fmt(t['cq'])} |")
    lines += ["", "**By group** (the groups swapped clients, so a big gap between groups points to one client being harder):", ""]
    for task, t in s["tasks"].items():
        for g, (gn, gm, gc) in t["groups"].items():
            lines.append(f"* {task}, Group {g}: {gn} people, by hand {fmt(gm, ' min')}, with Claude {fmt(gc, ' min')}")
    lines += ["", "**Read with care:**", ""]
    for task, t in s["tasks"].items():
        if t["m_unfinished"] or t["c_unfinished"]:
            lines.append(f"* {task}: {t['m_unfinished']} not finished by hand and {t['c_unfinished']} not finished with Claude. Their time is the time limit, so the real time by hand may be longer.")
        if t["n"] and t["nq"] < t["n"]:
            lines.append(f"* {task}: quality scores are missing for some rows; the quality average uses {t['nq']} scored rows.")
    if s["skipped"]:
        lines.append(f"* {s['skipped']} rows were left out because they did not have both a time by hand and a time with Claude.")
    lines += [
        "* The round by hand always came first, so people had some practice before the Claude round. Swapping clients between groups reduces this but does not remove it.",
        "* Times include reading and fixing Claude's draft.",
        "",
        "**Numbers for the resume lines:**",
        "",
    ]
    vm, ir = s["tasks"]["Variance memo"], s["tasks"]["Inquiry reply"]
    lines.append(f"* N = {n}; variance memo average {fmt(vm['m_mean'])} to {fmt(vm['c_mean'])} minutes; inquiry reply average {fmt(ir['m_mean'])} to {fmt(ir['c_mean'])} minutes.")
    return "\n".join(lines)


def write(text):
    md = RESULTS.read_text()
    if START not in md or END not in md:
        sys.exit("Could not find the AUTO START and AUTO END markers in results/results.md.")
    before = md.split(START)[0]
    after = md.split(END)[1]
    RESULTS.write_text(before + START + "\n" + text + "\n" + END + after)


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else SHEET
    text = report(summarize(load(path)))
    print(text)
    if len(sys.argv) > 2 and sys.argv[2] == "--no-write":
        return
    write(text)


if __name__ == "__main__":
    main()
