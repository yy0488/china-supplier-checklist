#!/usr/bin/env python3
"""Generate a supplier verification report and score red flags.

Usage:
    python3 check.py --company "Example Co., Ltd." --out report.md
    python3 check.py --score 2
"""
import argparse
import datetime
import pathlib

TEMPLATE = pathlib.Path(__file__).with_name("report-template.md")


def verdict(red_flags: int) -> str:
    if red_flags <= 0:
        return "Proceed with normal caution"
    if red_flags == 1:
        return "Caution - get the explanation in writing before paying"
    return "Do not pay until every red flag is resolved"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--company", help="Company name to put in the report")
    parser.add_argument("--out", default="report.md", help="Output file")
    parser.add_argument("--score", type=int, help="Score N red flags and exit")
    args = parser.parse_args()

    if args.score is not None:
        print(verdict(args.score))
        return

    if not args.company:
        parser.error("--company is required unless --score is used")

    text = TEMPLATE.read_text(encoding="utf-8")
    text = text.replace("- **Company:** ", f"- **Company:** {args.company}")
    today = datetime.date.today().isoformat()
    text = text.replace("- **Checked on:** ", f"- **Checked on:** {today}")
    pathlib.Path(args.out).write_text(text, encoding="utf-8")
    print(f"Wrote {args.out} for {args.company}")


if __name__ == "__main__":
    main()
