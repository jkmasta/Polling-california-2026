"""Build data/clean/Polling_California_2026_Poll_Inventory.xlsx from data/clean/polls.csv.

polls.csv is the source of truth. Edit the CSV, then run:

    python scripts/make_inventory_xlsx.py

The spreadsheet's two-party margin columns are Excel formulas, so they update
if a value is corrected in Excel. Requires: openpyxl.
"""
import csv
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "data" / "clean" / "polls.csv"
XLSX_PATH = ROOT / "data" / "clean" / "Polling_California_2026_Poll_Inventory.xlsx"

# (header in the spreadsheet, csv column or None for a formula column, kind)
COLUMNS = [
    ("Pollster", "pollster", "text"),
    ("Sponsor", "sponsor", "text"),
    ("Field start", "field_start", "date"),
    ("Field end", "field_end", "date"),
    ("Release date", "release_date", "date"),
    ("Population", "population", "text"),
    ("Sample size", "sample_size", "num"),
    ("MOE (± pts)", "moe", "num"),
    ("Mode", "mode", "text"),
    ("Becerra %", "becerra", "num"),
    ("Hilton %", "hilton", "num"),
    ("Gov. undecided %", "gov_undecided", "num"),
    ("Gov. margin (D−R, two-party)", ("becerra", "hilton"), "margin"),
    ("Prop 39 Yes %", "prop39_yes", "num"),
    ("Prop 39 No %", "prop39_no", "num"),
    ("Prop 39 margin (two-party)", ("prop39_yes", "prop39_no"), "margin"),
    ("Prop 40 Yes %", "prop40_yes", "num"),
    ("Prop 40 No %", "prop40_no", "num"),
    ("Prop 40 margin (two-party)", ("prop40_yes", "prop40_no"), "margin"),
    ("Prop 41 Yes %", "prop41_yes", "num"),
    ("Prop 41 No %", "prop41_no", "num"),
    ("Prop 42 Yes %", "prop42_yes", "num"),
    ("Prop 42 No %", "prop42_no", "num"),
    ("Status", "status", "text"),
    ("Source URL", "source_url", "url"),
    ("Notes", "notes", "text"),
]
WIDTHS = {"text": 16, "date": 13, "num": 9, "margin": 13, "url": 40}
WIDE = {"pollster": 30, "sponsor": 26, "mode": 28, "population": 18, "status": 18, "notes": 60}


def convert(value, kind):
    if value == "":
        return None
    if kind == "date":
        return date.fromisoformat(value)
    if kind == "num":
        number = float(value)
        return int(number) if number.is_integer() else number
    return value


def main():
    with open(CSV_PATH, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    wb = Workbook()
    ws = wb.active
    ws.title = "Polls"
    letter = {}
    for i, (header, key, kind) in enumerate(COLUMNS, start=1):
        if kind != "margin":
            letter[key] = get_column_letter(i)

    base = Font(name="Arial", size=10)
    blue = Font(name="Arial", size=10, color="0000FF")
    bold = Font(name="Arial", size=10, bold=True)
    grey = PatternFill("solid", fgColor="D9D9D9")
    rule = Border(bottom=Side(style="thin", color="BFBFBF"))

    for c, (header, key, kind) in enumerate(COLUMNS, start=1):
        cell = ws.cell(1, c, header)
        cell.font, cell.fill, cell.border = bold, grey, rule
        cell.alignment = Alignment(wrap_text=True, vertical="top")
        width = WIDE.get(key, WIDTHS[kind]) if isinstance(key, str) else WIDTHS[kind]
        ws.column_dimensions[get_column_letter(c)].width = width

    for r, row in enumerate(rows, start=2):
        for c, (header, key, kind) in enumerate(COLUMNS, start=1):
            cell = ws.cell(r, c)
            if kind == "margin":
                a, b = letter[key[0]], letter[key[1]]
                cell.value = (f'=IF(OR({a}{r}="",{b}{r}=""),"",'
                              f'100*({a}{r}-{b}{r})/({a}{r}+{b}{r}))')
                cell.number_format = "+0.0;-0.0;0.0"
                cell.font = base
            else:
                cell.value = convert(row[key], kind)
                cell.font = blue
                if kind == "date":
                    cell.number_format = "mmm d, yyyy"
                if kind == "url" and cell.value:
                    cell.hyperlink = cell.value
            cell.alignment = Alignment(vertical="top", wrap_text=kind in ("text",))
    ws.row_dimensions[1].height = 42
    ws.freeze_panes = "B2"

    notes = wb.create_sheet("Notes")
    lines = [
        ["Polling California 2026: verified poll inventory"],
        ["Built from data/clean/polls.csv by scripts/make_inventory_xlsx.py. Edit the CSV, not this file."],
        [],
        ["Blue text", "Values typed in from a source (inputs)."],
        ["Black text", "Formulas: two-party margin = 100 × (Yes − No) / (Yes + No); Becerra in place of Yes for governor. Undecideds dropped."],
        ["Blank cell", "Not reported in the source used, or not asked."],
        ["Inclusion rule", "Only polls verified from the pollster's release or a named news report of it. No aggregator-only polls."],
        ["Method", "AAPOR Task Force on 2024 Pre-Election Polling (2025), as presented in PS 101, Oct. 6, 2026."],
        ["Full source list", "SOURCES.md in this repository."],
    ]
    for line in lines:
        notes.append(line)
    for row in notes.iter_rows():
        for cell in row:
            cell.font = Font(name="Arial", size=10, bold=cell.column == 1)
            cell.alignment = Alignment(wrap_text=True, vertical="top")
    notes["A1"].font = Font(name="Arial", size=12, bold=True)
    notes.column_dimensions["A"].width = 22
    notes.column_dimensions["B"].width = 100

    wb.save(XLSX_PATH)
    print(f"Wrote {XLSX_PATH.relative_to(ROOT)} with {len(rows)} polls")


if __name__ == "__main__":
    main()
