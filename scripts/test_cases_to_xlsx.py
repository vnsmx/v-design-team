#!/usr/bin/env python3
"""Turn a project's test-cases.md into a formatted Excel workbook.

Usage:
    python3 scripts/test_cases_to_xlsx.py projects/<slug>/04-testing/test-cases.md [output.xlsx]

The Markdown file is the master copy. The workbook is generated from it, so
edit the Markdown and run this script again rather than editing the workbook.
Output defaults to test-cases.xlsx next to the Markdown file.

Sheets: Read me · Coverage · Test Cases · Steps · Results · Gaps
"""
from __future__ import annotations

import re
import sys
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

FONT = "Arial"
HEADER_FILL = PatternFill("solid", start_color="1F3A5F")
HEADER_FONT = Font(name=FONT, bold=True, color="FFFFFF", size=10)
BODY_FONT = Font(name=FONT, size=10)
TITLE_FONT = Font(name=FONT, bold=True, size=14)
BOLD = Font(name=FONT, bold=True, size=10)
THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP_TOP = Alignment(wrap_text=True, vertical="top")

STATUSES = ["Not run", "Pass", "Fail", "Blocked"]
METHODS = ["—", "Real", "Expert", "Simulated"]
TYPES = ["happy", "alternative", "error-recovery", "edge", "accessibility", "content", "responsive"]
PRIORITIES = ["P1", "P2", "P3"]
STATUS_FILLS = {
    "Pass": "C6EFCE",
    "Fail": "FFC7CE",
    "Blocked": "FFEB9C",
    "Not run": "EDEDED",
}

PLACEHOLDER = re.compile(r"^\s*(<[^>]*>|—|-)?\s*$")


# ---------- Markdown parsing ----------

def split_row(line: str) -> list[str]:
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in line.split("|")]


def is_separator(line: str) -> bool:
    return bool(re.fullmatch(r"\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*", line))


def tables_in(text: str) -> list[tuple[list[str], list[list[str]]]]:
    """Return every Markdown table in text as (header, rows)."""
    lines = text.splitlines()
    out, i = [], 0
    while i < len(lines) - 1:
        if lines[i].lstrip().startswith("|") and is_separator(lines[i + 1]):
            header = split_row(lines[i])
            rows, j = [], i + 2
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                cells = split_row(lines[j])
                cells += [""] * (len(header) - len(cells))
                rows.append(cells[: len(header)])
                j += 1
            out.append((header, rows))
            i = j
        else:
            i += 1
    return out


def section(text: str, number: int) -> str:
    """Text of '## <number>.' up to the next '## ' heading."""
    m = re.search(rf"^## {number}\.[^\n]*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return m.group(1) if m else ""


def clean(value: str) -> str:
    value = value.replace("<br>", "\n").replace("<br/>", "\n").strip()
    value = re.sub(r"\*\*(.+?)\*\*", r"\1", value)
    value = re.sub(r"`([^`]*)`", r"\1", value)
    return "" if PLACEHOLDER.match(value) else value


def header_value(text: str, label: str) -> str:
    m = re.search(rf"{re.escape(label)}:\s*\**([^·\n*]+)", text)
    return clean(m.group(1)) if m else ""


def parse(md: str) -> dict:
    title = re.search(r"^# Test Cases:\s*(.+)$", md, re.M)
    meta = {
        "project": clean(title.group(1)) if title else "",
        "version": header_value(md, "Version"),
        "date": header_value(md, "Date"),
        "design_version": header_value(md, "Design version under test"),
        "review_status": "",
    }
    rs = re.search(r"Review status:\s*(.+)$", md, re.M)
    if rs:
        bolded = re.search(r"\*\*(.+?)\*\*", rs.group(1))
        meta["review_status"] = bolded.group(1) if bolded else clean(rs.group(1))

    cases: dict[str, dict] = {}
    order: list[str] = []

    def case(tc_id: str) -> dict:
        if tc_id not in cases:
            cases[tc_id] = {"id": tc_id, "steps": [], "results": []}
            order.append(tc_id)
        return cases[tc_id]

    # Section 1: summary table
    for header, rows in tables_in(section(md, 1)):
        h = [c.lower() for c in header]
        if "id" not in h:
            continue
        col = {name: h.index(name) for name in h}
        for r in rows:
            tc_id = clean(r[col["id"]])
            if not re.match(r"TC-\d+", tc_id):
                continue
            c = case(tc_id)
            for key, name in [("title", "title"), ("scenario", "scenario"), ("type", "type"),
                              ("priority", "priority"), ("screen", "screen / figma frame"),
                              ("method", "method"), ("status", "status"), ("issue", "issue")]:
                if name in col and clean(r[col[name]]):
                    c[key] = clean(r[col[name]])

    # Section 2: detail blocks
    for m in re.finditer(r"^### (TC-\d+):?\s*(.*?)\n(.*?)(?=^### |^## |\Z)", section(md, 2), re.S | re.M):
        tc_id, title, body = m.group(1), clean(m.group(2)), m.group(3)
        c = case(tc_id)
        if title and not c.get("title"):
            c["title"] = title
        for header, rows in tables_in(body):
            h = [x.lower() for x in header]
            if h[:2] == ["field", "detail"]:
                for field, detail in rows:
                    key = clean(field).lower()
                    value = clean(detail)
                    if not value:
                        continue
                    if key == "scenario":
                        c.setdefault("scenario", value)
                    elif key.startswith("type"):
                        parts = [p.strip() for p in value.split("/")]
                        c.setdefault("type", parts[0])
                        if len(parts) > 1:
                            c.setdefault("priority", parts[1])
                    else:
                        c[key] = value
            elif h[:3] == ["step", "action", "expected result"]:
                for step, action, expected in (r[:3] for r in rows):
                    if clean(action) or clean(expected):
                        c["steps"].append((clean(step), clean(action), clean(expected)))
            elif h[:2] == ["run", "date"]:
                for r in rows:
                    rec = dict(zip(h, (clean(x) for x in r)))
                    if any(rec.get(k) for k in ("date", "method", "actual result", "evidence (file / timestamp)")):
                        c["results"].append(rec)
        pc = re.search(r"\*\*Pass criteria:\*\*\s*(.+)", body)
        if pc:
            c["pass criteria"] = clean(pc.group(1))
        ac = re.search(r"\*\*Accessibility checks\*\*[^:]*:\s*(.+)", body)
        if ac:
            c["accessibility"] = clean(ac.group(1))

    gaps = []
    for header, rows in tables_in(section(md, 3)):
        for r in rows:
            if any(clean(x) for x in r):
                gaps.append([clean(x) for x in r])
        gaps_header = header
        break
    else:
        gaps_header = ["Test case", "Missing frame or state", "Logged for Designer", "Status"]

    return {"meta": meta, "cases": [cases[i] for i in order], "gaps": (gaps_header, gaps)}


# ---------- Workbook ----------

def style_header(ws, row: int, ncols: int) -> None:
    for col in range(1, ncols + 1):
        cell = ws.cell(row=row, column=col)
        cell.fill, cell.font, cell.border = HEADER_FILL, HEADER_FONT, BORDER
        cell.alignment = Alignment(wrap_text=True, vertical="center")


def write_table(ws, start_row: int, header: list[str], rows: list[list], widths: list[int]) -> int:
    for i, name in enumerate(header, 1):
        ws.cell(row=start_row, column=i, value=name)
    style_header(ws, start_row, len(header))
    for r, values in enumerate(rows, start_row + 1):
        for c, v in enumerate(values, 1):
            cell = ws.cell(row=r, column=c, value=v if v != "" else None)
            cell.font, cell.alignment, cell.border = BODY_FONT, WRAP_TOP, BORDER
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    last = start_row + max(len(rows), 1)
    ws.auto_filter.ref = f"A{start_row}:{get_column_letter(len(header))}{last}"
    ws.freeze_panes = ws.cell(row=start_row + 1, column=2)
    return last


def add_list(ws, col_letter: str, first: int, last: int, values: list[str]) -> None:
    dv = DataValidation(type="list", formula1='"' + ",".join(values) + '"', allow_blank=True)
    dv.add(f"{col_letter}{first}:{col_letter}{last}")
    ws.add_data_validation(dv)


def status_colours(ws, rng: str, col_letter: str, first: int) -> None:
    for status, colour in STATUS_FILLS.items():
        ws.conditional_formatting.add(
            rng, FormulaRule(formula=[f'${col_letter}{first}="{status}"'],
                             fill=PatternFill("solid", start_color=colour)))


def numbered(items: list[str]) -> str:
    return "\n".join(f"{i}. {t}" for i, t in enumerate(items, 1) if t)


def build(data: dict, source: Path, out: Path) -> None:
    meta, cases = data["meta"], data["cases"]
    wb = Workbook()

    # Read me
    ws = wb.active
    ws.title = "Read me"
    ws["A1"] = f"Test Cases: {meta['project'] or source.parent.parent.name}"
    ws["A1"].font = TITLE_FONT
    info = [
        ("Version", meta["version"]),
        ("Date", meta["date"]),
        ("Design version under test", meta["design_version"]),
        ("Review status", meta["review_status"]),
        ("Generated from", str(source)),
        ("Generated on", date.today().isoformat()),
        ("", ""),
        ("Master copy", "The Markdown file is the master copy. This workbook is regenerated from it: "
                        "send comments to the Tester, don't edit here."),
        ("Sheets", "Coverage: counts · Test Cases: one row per case · Steps: one row per step · "
                   "Results: every run · Gaps: missing frames or states"),
        ("Status", "Not run · Pass · Fail · Blocked. Pass or Fail is only recorded after the case has run."),
        ("Method", "Real (participant session) · Expert (heuristic or accessibility check) · "
                   "Simulated (walkthrough, preparation only, not user validation) · — (not run yet)"),
        ("Priority", "P1 = must pass before G3 · P2 = should pass · P3 = nice to have"),
        ("Type", " · ".join(TYPES)),
    ]
    for r, (k, v) in enumerate(info, 3):
        ws.cell(row=r, column=1, value=k or None).font = BOLD
        cell = ws.cell(row=r, column=2, value=v or None)
        cell.font, cell.alignment = BODY_FONT, WRAP_TOP
    ws.column_dimensions["A"].width = 26
    ws.column_dimensions["B"].width = 100

    # Test Cases
    tc = wb.create_sheet("Test Cases")
    header = ["ID", "Title", "Scenario", "Type", "Priority", "Screen / Figma frame", "What it checks",
              "User / segment", "Preconditions", "Test data", "Start frame", "Steps", "Expected results",
              "Pass criteria", "Accessibility checks", "Method (latest run)", "Status (latest run)",
              "Actual result (latest run)", "Evidence", "Issue"]
    rows = []
    for c in cases:
        latest = c["results"][-1] if c["results"] else {}
        rows.append([
            c["id"], c.get("title", ""), c.get("scenario", ""), c.get("type", ""), c.get("priority", ""),
            c.get("screen", ""), c.get("what it checks", ""), c.get("user / segment", ""),
            c.get("preconditions", ""), c.get("test data", ""), c.get("start frame", ""),
            numbered([s[1] for s in c["steps"]]), numbered([s[2] for s in c["steps"]]),
            c.get("pass criteria", ""), c.get("accessibility", ""),
            latest.get("method") or c.get("method", "") or "—",
            latest.get("status") or c.get("status", "") or "Not run",
            latest.get("actual result", ""), latest.get("evidence (file / timestamp)", ""),
            latest.get("issue") or c.get("issue", ""),
        ])
    widths = [9, 30, 18, 14, 9, 22, 30, 20, 28, 24, 22, 45, 45, 32, 24, 14, 13, 32, 24, 10]
    last = write_table(tc, 1, header, rows, widths)
    add_list(tc, "D", 2, last, TYPES)
    add_list(tc, "E", 2, last, PRIORITIES)
    add_list(tc, "P", 2, last, METHODS)
    add_list(tc, "Q", 2, last, STATUSES)
    status_colours(tc, f"Q2:Q{last}", "Q", 2)
    n_cases = max(len(rows), 1)

    # Steps
    st = wb.create_sheet("Steps")
    step_rows = [[c["id"], c.get("title", ""), s[0], s[1], s[2]] for c in cases for s in c["steps"]]
    write_table(st, 1, ["Test case", "Title", "Step", "Action", "Expected result"], step_rows, [10, 30, 7, 55, 55])

    # Results
    rs = wb.create_sheet("Results")
    res_rows = [[c["id"], r.get("run", ""), r.get("date", ""), r.get("method", ""), r.get("actual result", ""),
                 r.get("status", ""), r.get("evidence (file / timestamp)", ""), r.get("issue", "")]
                for c in cases for r in c["results"]]
    res_last = write_table(rs, 1, ["Test case", "Run", "Date", "Method", "Actual result", "Status", "Evidence", "Issue"],
                           res_rows, [10, 6, 12, 12, 45, 11, 30, 10])
    add_list(rs, "D", 2, res_last, METHODS)
    add_list(rs, "F", 2, res_last, STATUSES)
    status_colours(rs, f"F2:F{res_last}", "F", 2)

    # Gaps
    gp = wb.create_sheet("Gaps")
    g_header, g_rows = data["gaps"]
    write_table(gp, 1, g_header, g_rows, [12, 45, 20, 14])

    # Coverage (formulas over the Test Cases sheet)
    cv = wb.create_sheet("Coverage", 1)
    cv["A1"] = "Coverage"
    cv["A1"].font = TITLE_FONT
    rng = lambda col: f"'Test Cases'!${col}$2:${col}${n_cases + 1}"
    blocks = [
        ("By status", "Q", STATUSES),
        ("By priority", "E", PRIORITIES),
        ("By type", "D", TYPES),
        ("By method", "P", METHODS),
    ]
    r = 3
    cv.cell(row=r, column=1, value="Test cases total").font = BOLD
    cv.cell(row=r, column=2, value=f"=COUNTA({rng('A')})").font = BOLD
    r += 2
    for title, col, values in blocks:
        cv.cell(row=r, column=1, value=title)
        cv.cell(row=r, column=2, value="Count")
        cv.cell(row=r, column=3, value="Share")
        style_header(cv, r, 3)
        for v in values:
            r += 1
            cv.cell(row=r, column=1, value=v).font = BODY_FONT
            cv.cell(row=r, column=2, value=f'=COUNTIF({rng(col)},"{v}")').font = BODY_FONT
            share = cv.cell(row=r, column=3, value=f"=IF($B$3=0,0,B{r}/$B$3)")
            share.font, share.number_format = BODY_FONT, "0%"
        r += 2
    cv.cell(row=r, column=1, value="P1 cases not yet passed").font = BOLD
    cv.cell(row=r, column=2,
            value=f'=COUNTIFS({rng("E")},"P1",{rng("Q")},"<>Pass")').font = BOLD
    cv.cell(row=r + 1, column=1,
            value="Counts update automatically from the Test Cases sheet.").font = Font(name=FONT, italic=True, size=9)
    cv.column_dimensions["A"].width = 26
    cv.column_dimensions["B"].width = 10
    cv.column_dimensions["C"].width = 10

    # Coverage counts are formulas: make Excel and LibreOffice compute them when the file opens.
    wb.calculation.fullCalcOnLoad = True
    out.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out)


def main() -> int:
    if len(sys.argv) not in (2, 3):
        print(__doc__)
        return 1
    source = Path(sys.argv[1])
    out = Path(sys.argv[2]) if len(sys.argv) == 3 else source.with_suffix(".xlsx")
    data = parse(source.read_text(encoding="utf-8"))
    build(data, source, out)
    statuses = {}
    for c in data["cases"]:
        s = (c["results"][-1].get("status") if c["results"] else None) or c.get("status") or "Not run"
        statuses[s] = statuses.get(s, 0) + 1
    print(f"Wrote {out}: {len(data['cases'])} test cases "
          f"({', '.join(f'{k} {v}' for k, v in sorted(statuses.items())) or 'none'})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
