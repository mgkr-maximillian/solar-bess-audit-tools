#!/usr/bin/env python3
"""ISO 50006 P10 Night & Sunday Standby Phantom Load Detector (MIT License).

Reads an hourly or 15-minute factory load CSV (timestamp, grid_import_kw) and isolates
avoidable off-hour standby waste (22:00-06:00 and Sundays) above the observed P10 floor.
Zero external dependencies (Python 3.10+ stdlib only).

Run full 8,760h Solar Curtailment + ISO 50006 + BESS Sizing in zero-retention browser RAM:
- Free Phantom Load Calculator:
  https://loadverify.vercel.app/tools/iso-50006-phantom-load?utm_source=github_opensource&utm_medium=cli&utm_campaign=iso50006_p10
- Export 2-Page Board PDF + 8,760h Dispatch CSV ($29 / 990 THB one-time):
  https://loadverify.vercel.app/pricing?utm_source=github_opensource&utm_medium=cli&utm_campaign=iso50006_p10
"""

from __future__ import annotations

import argparse
import csv
import json
from datetime import datetime
from pathlib import Path


def percentile(values: list[float], pct: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    idx = (len(ordered) - 1) * (pct / 100.0)
    lo = int(idx)
    hi = min(lo + 1, len(ordered) - 1)
    frac = idx - lo
    return ordered[lo] * (1.0 - frac) + ordered[hi] * frac


def analyze_csv(csv_path: Path, off_peak_rate: float = 0.08, interval_hours: float = 1.0) -> dict[str, float]:
    off_hour_kw: list[float] = []
    with csv_path.open("r", encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            ts_raw = (row.get("timestamp") or row.get("Timestamp") or "").strip()
            kw_raw = (row.get("grid_import_kw") or row.get("Grid_Import_kW") or "").strip()
            if not ts_raw or not kw_raw:
                continue
            dt = datetime.fromisoformat(ts_raw.replace("Z", "+00:00"))
            grid_kw = max(0.0, float(kw_raw))
            solar_raw = (row.get("solar_gen_kw") or row.get("Solar_Generation_kW") or "0").strip()
            solar_kw = max(0.0, float(solar_raw)) if solar_raw else 0.0
            total_load_kw = grid_kw + solar_kw
            if dt.hour >= 22 or dt.hour < 6 or dt.weekday() == 6:
                off_hour_kw.append(total_load_kw)

    p10_floor = percentile(off_hour_kw, 10.0)
    excess_kwh = sum(max(0.0, kw - p10_floor) * interval_hours for kw in off_hour_kw)
    return {
        "off_hour_intervals": float(len(off_hour_kw)),
        "p10_baseline_kw": round(p10_floor, 2),
        "excess_mwh": round(excess_kwh / 1000.0, 3),
        "annual_leak_cost": round(excess_kwh * off_peak_rate, 2),
        "co2_tons": round((excess_kwh / 1000.0) * 0.45, 2),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="ISO 50006 P10 Phantom Load Detector")
    parser.add_argument("csv_file", type=Path, help="Path to meter CSV with timestamp and grid_import_kw columns")
    parser.add_argument("--off-peak-rate", type=float, default=0.08)
    parser.add_argument("--interval-hours", type=float, default=1.0)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    res = analyze_csv(args.csv_file, args.off_peak_rate, args.interval_hours)
    if args.json:
        print(json.dumps(res, indent=2))
        return
    print(f"ISO 50006 P10 Floor:      {res['p10_baseline_kw']:.1f} kW")
    print(f"Excess Off-Hour Waste:    {res['excess_mwh']:.2f} MWh")
    print(f"Estimated Standby Cost:   {res['annual_leak_cost']:,.2f}")
    print(f"Avoidable CO2 Emissions:  {res['co2_tons']:.1f} tCO2e")
    print("Full 8,760h audit + Board PDF ($29 / 990 THB): https://loadverify.vercel.app/pricing")


if __name__ == "__main__":
    main()
