#!/usr/bin/env python3
"""Germany RLM 15-Minute Semicolon CSV Parser & Leistungspreis Screener (MIT License).

Parses standard German Lastgang (RLM) CSV exports using semicolon delimiters and comma
decimals (e.g. 01.01.2026;00:15;142,5), computes annual 15-min peak demand (kW), and
estimates annual Netzentgelt Leistungspreis savings for C&I LFP peak shaving.

Upload raw RLM files directly in browser RAM (zero server retention, German UI + EUR):
- Germany RLM Peak-Shaving Calculator:
  https://loadverify.vercel.app/tools/germany-gewerbespeicher-peak-shaving-rechner?utm_source=github_opensource&utm_medium=cli&utm_campaign=germany_rlm
- Board PDF Pass + 8,760h Dispatch CSV (EUR / USD one-time):
  https://loadverify.vercel.app/pricing?currency=EUR&utm_source=github_opensource&utm_medium=cli&utm_campaign=germany_rlm
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


def parse_german_float(raw: str) -> float:
    cleaned = raw.strip().replace(".", "").replace(",", ".")
    return float(cleaned)


def screen_rlm_csv(path: Path, leistungspreis_eur_kw_yr: float = 140.0, target_shave_pct: float = 15.0) -> dict[str, float]:
    values_kw: list[float] = []
    with path.open("r", encoding="utf-8-sig", newline="") as fh:
        reader = csv.reader(fh, delimiter=";")
        for row in reader:
            if len(row) < 3:
                continue
            try:
                values_kw.append(max(0.0, parse_german_float(row[2])))
            except ValueError:
                continue

    if not values_kw:
        raise ValueError("No numeric 15-minute kW rows parsed from semicolon CSV.")

    peak_kw = max(values_kw)
    avg_kw = sum(values_kw) / len(values_kw)
    shave_kw = peak_kw * (target_shave_pct / 100.0)
    annual_savings_eur = shave_kw * leistungspreis_eur_kw_yr
    return {
        "rows": float(len(values_kw)),
        "peak_kw": round(peak_kw, 2),
        "avg_kw": round(avg_kw, 2),
        "full_load_hours": round((avg_kw * 8760.0) / peak_kw, 1) if peak_kw > 0 else 0.0,
        "shave_kw": round(shave_kw, 2),
        "annual_leistungspreis_savings_eur": round(annual_savings_eur, 2),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Germany RLM 15-Min Leistungspreis Screener")
    parser.add_argument("csv_file", type=Path, help="Semicolon-delimited RLM CSV (Date;Time;kW)")
    parser.add_argument("--leistungspreis", type=float, default=140.0)
    parser.add_argument("--shave-pct", type=float, default=15.0)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    res = screen_rlm_csv(args.csv_file, args.leistungspreis, args.shave_pct)
    if args.json:
        print(json.dumps(res, indent=2))
        return
    print(f"Parsed Intervals:     {int(res['rows']):,}")
    print(f"Observed Peak Load:   {res['peak_kw']:.1f} kW (VBh: {res['full_load_hours']:.0f} h/yr)")
    print(f"Target Peak Shave:    {res['shave_kw']:.1f} kW")
    print(f"Annual Savings:       EUR {res['annual_leistungspreis_savings_eur']:,.0f}/yr")
    print("Full 8,760h RLM audit + Board PDF: https://loadverify.vercel.app/pricing?currency=EUR")


if __name__ == "__main__":
    main()
