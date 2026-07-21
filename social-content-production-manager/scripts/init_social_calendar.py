#!/usr/bin/env python3
"""Initialize a reusable social content calendar workbook."""

from __future__ import annotations

import argparse
from datetime import date, timedelta
from pathlib import Path

try:
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter
except ImportError as exc:  # pragma: no cover
    raise SystemExit("openpyxl is required to create .xlsx calendars") from exc


CALENDAR_HEADERS = [
    "Week",
    "Suggested Publish Time",
    "Date",
    "Day",
    "Platform",
    "Content Pillar",
    "Format",
    "Topic / Internal Title",
    "Internal Notes / Script Brief",
    "Status",
    "Publish Time",
    "Publish URL",
    "Asset Status",
    "First Frame / Cover Copy",
    "Asset Path",
    "Reuse Platforms",
    "Priority",
    "Next Action",
    "Publish Title",
    "Publish Caption / Description",
    "Publish Title Translation",
    "Publish Caption Translation",
    "Hashtags",
    "CTA",
    "Impressions / Reach",
    "Views / Plays",
    "Clicks",
    "Saves",
    "Likes / Reactions",
    "Comments",
    "Shares",
    "Follower Change",
    "Current Followers",
    "Data Updated Date",
    "Review Notes",
    "Engagement Rate",
]

SNAPSHOT_HEADERS = [
    "Data Updated Date",
    "Platform",
    "Reporting Period",
    "Account / Page",
    "Current Followers",
    "Following",
    "Content Count",
    "Views / Monthly Views",
    "Reach",
    "Interactions",
    "Follower Growth",
    "Unfollows",
    "Net Follows",
    "Profile Visits / Pin Clicks",
    "Video / Reels Views",
    "Watch Time",
    "Messages",
    "Contacts",
    "Orders / Conversions",
    "Notes",
    "Review Notes",
]


def style_sheet(ws, widths):
    header_fill = PatternFill("solid", fgColor="0B7A5B")
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = Font(color="FFFFFF", bold=True)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    for i, width in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = width
    ws.freeze_panes = "A2"
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(vertical="top", wrap_text=True)


def build_calendar(output: Path, brand: str, start: date, weeks: int, platforms: list[str]):
    wb = Workbook()
    ws = wb.active
    ws.title = "Content Calendar"
    ws.append(CALENDAR_HEADERS)

    total_days = weeks * 7
    row = 2
    for offset in range(total_days):
        current = start + timedelta(days=offset)
        platform = platforms[offset % len(platforms)]
        ws.cell(row, 1).value = f"Week {offset // 7 + 1}"
        ws.cell(row, 3).value = current.isoformat()
        ws.cell(row, 4).value = current.strftime("%A")
        ws.cell(row, 5).value = platform
        ws.cell(row, 10).value = "Needs content"
        ws.cell(row, 13).value = "Not started"
        ws.cell(row, 17).value = "Medium"
        row += 1

    style_sheet(ws, [12, 24, 12, 12, 16, 18, 18, 32, 44, 18, 18, 34, 16, 28, 38, 18, 12, 34, 34, 64, 34, 64, 44, 30, 16, 14, 12, 12, 16, 12, 12, 16, 16, 18, 54, 18])

    brief = wb.create_sheet("Brand Brief")
    brief.append(["Field", "Value"])
    for key, value in [
        ("Brand", brand),
        ("Target country / language", ""),
        ("Audience", ""),
        ("Website", ""),
        ("Product / service scope", ""),
        ("Brand voice", ""),
        ("Forbidden claims", ""),
        ("Asset folder", ""),
    ]:
        brief.append([key, value])
    style_sheet(brief, [28, 72])

    snap = wb.create_sheet("Account Snapshot")
    snap.append(SNAPSHOT_HEADERS)
    style_sheet(snap, [18, 16, 24, 22, 16, 12, 16, 20, 14, 14, 16, 12, 12, 22, 20, 14, 12, 12, 16, 44, 60])

    dashboard = wb.create_sheet("Dashboard")
    dashboard.append([f"{brand} Social Content Dashboard"])
    dashboard.append([])
    dashboard.append(["Metric", "Value"])
    dashboard.append(["Total planned posts", '=COUNTA(\'Content Calendar\'!H2:H500)'])
    dashboard.append(["Needs content", '=COUNTIF(\'Content Calendar\'!J2:J500,"Needs content")'])
    dashboard.append(["Ready to publish", '=COUNTIF(\'Content Calendar\'!J2:J500,"Ready to publish")'])
    dashboard.append(["Published", '=COUNTIF(\'Content Calendar\'!J2:J500,"Published")'])
    style_sheet(dashboard, [28, 18])

    output.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output)


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, help="Output .xlsx path")
    parser.add_argument("--brand", default="Brand", help="Brand name")
    parser.add_argument("--start-date", default=date.today().isoformat(), help="YYYY-MM-DD")
    parser.add_argument("--weeks", type=int, default=4)
    parser.add_argument("--platforms", default="Instagram,TikTok/Reels,Pinterest,Facebook")
    return parser.parse_args()


def main():
    args = parse_args()
    platforms = [p.strip() for p in args.platforms.split(",") if p.strip()]
    if not platforms:
        raise SystemExit("Provide at least one platform")
    build_calendar(Path(args.output), args.brand, date.fromisoformat(args.start_date), args.weeks, platforms)
    print(args.output)


if __name__ == "__main__":
    main()
