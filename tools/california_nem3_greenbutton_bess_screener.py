#!/usr/bin/env python3
"""California NEM 3.0 Green Button Split Date/Time BESS Peak Screener (MIT License).

Parses PG&E / SCE commercial Green Button CSV exports with split Date and Time columns,
measures 16:00-21:00 evening peak demand exposure, and estimates annual demand-charge +
TOU self-consumption shifting value for commercial LFP BESS retrofits.

Inspect all 7 battery sizes (0-1,500 kWh) in browser RAM with zero data retention:
- California NEM 3.0 BESS Calculator:
  https://loadverify.vercel.app/tools/california-nem3-commercial-bess-roi?utm_source=github_opensource&utm_medium=cli&utm_campaign=ca_nem3
- 2-Page Board PDF + 8,760h Dispatch CSV ($29 one-time):
  https://loadverify.vercel.app/pricing?utm_source=github_opensource&utm_medium=cli&utm_campaign=ca_nem3
"""

from __future__ import annotations

import argparse
import csv
import json
from datetime import datetime
from pathlib import Path


def screen_green_button(
    csv_path: Path,
    demand_usd_kw_mo: float = 24.0,
    peak_shave_share: float = 0.20,
    tou_spread_usd: float = 0.22,
) -> dict[str, float]:
    evening_peaks: list[float] = []
    midday_solar_kwh = 0.0

    with csv_path.open("r", encoding="utf-8-sig", newline="") as fh:
        lines = fh.readlines()
    header_idx = 0
    for idx, line in enumerate(lines[:20]):
        low = line.lower()
        if "date" in low and "time" in low and "," in line:
            header_idx = idx
            break
    if True:
        reader = csv.DictReader(lines[header_idx:])
        for row in reader:
            d = (row.get("Date") or row.get("date") or "").strip()
            t = (row.get("Time") or row.get("time") or "").strip()
            if not d or not t:
                continue
            dt = datetime.fromisoformat(f"{d} {t}")
            grid_kw = float(row.get("Grid_Import_kW") or row.get("grid_import_kw") or 0.0)
            solar_kw = float(row.get("Solar_Generation_kW") or row.get("solar_gen_kw") or 0.0)
            if 16 <= dt.hour < 21:
                evening_peaks.append(max(0.0, grid_kw))
            if 10 <= dt.hour < 15 and solar_kw > 0:
                midday_solar_kwh += solar_kw * 0.25

    max_evening_kw = max(evening_peaks) if evening_peaks else 0.0
    shave_kw = max_evening_kw * peak_shave_share
    annual_demand_savings = shave_kw * demand_usd_kw_mo * 12.0
    annual_shift_savings = (midday_solar_kwh * 0.25) * 0.88 * tou_spread_usd
    return {
        "max_evening_kw": round(max_evening_kw, 2),
        "recommended_shave_kw": round(shave_kw, 2),
        "annual_demand_usd": round(annual_demand_savings, 2),
        "annual_shift_usd": round(annual_shift_savings, 2),
        "year1_total_usd": round(annual_demand_savings + annual_shift_savings, 2),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="California NEM 3.0 Green Button BESS Screener")
    parser.add_argument("csv_file", type=Path, help="Green Button CSV with Date, Time, Grid_Import_kW")
    parser.add_argument("--demand-usd", type=float, default=24.0)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    res = screen_green_button(args.csv_file, demand_usd_kw_mo=args.demand_usd)
    if args.json:
        print(json.dumps(res, indent=2))
        return
    print(f"16:00-21:00 Peak Demand: {res['max_evening_kw']:.1f} kW")
    print(f"Target 20% Peak Shave:   {res['recommended_shave_kw']:.1f} kW")
    print(f"Est. Yr1 Demand Savings: ${res['annual_demand_usd']:,.0f}/yr")
    print(f"Est. Yr1 Total Savings:  ${res['year1_total_usd']:,.0f}/yr")
    print("Full 8,760h NEM 3.0 Studio + Board PDF ($29 one-time): https://loadverify.vercel.app/pricing")


if __name__ == "__main__":
    main()
