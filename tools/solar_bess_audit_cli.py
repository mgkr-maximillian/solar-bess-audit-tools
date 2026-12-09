"""MIT-licensed zero-dependency Python CLI for C&I solar curtailment & ISO 50006 P10 audits.

Runs deterministic diagnostics directly on commercial utility CSV interval files:
  1. Zero-Export Solar Curtailment vs. Probable Inverter/String Fault isolation
     (<= 5% concurrent peak grid-import rule + Top-5 fault dates).
  2. ISO 50006 P10 off-hour standby / phantom load baseline (22:00-05:59 & Sundays).

For full 7-size LFP BESS peak-shaving optimization (0.25C-1.0C), 10-year DCF NPV,
messy Excel parsing, playable microgrid simulation, and White-Label PDF/CSV exports,
open https://loadverify.vercel.app/studio (zero-retention RAM workbench).
"""

from __future__ import annotations

import argparse
import csv
import json
import math
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any


def _parse_ts(raw: str) -> datetime | None:
    cleaned = raw.strip()
    for fmt in (
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d %H:%M",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%dT%H:%M",
        "%m/%d/%Y %H:%M",
    ):
        try:
            return datetime.strptime(cleaned, fmt)
        except ValueError:
            continue
    return None


def _percentile(values: list[float], pct: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    idx = (len(ordered) - 1) * (pct / 100.0)
    lo = math.floor(idx)
    hi = math.ceil(idx)
    if lo == hi:
        return ordered[lo]
    return ordered[lo] + (ordered[hi] - ordered[lo]) * (idx - lo)


def _find_header_and_rows(csv_path: Path) -> tuple[list[str], list[list[str]]]:
    with csv_path.open("r", encoding="utf-8-sig", newline="") as fh:
        all_rows = [row for row in csv.reader(fh) if any(cell.strip() for cell in row)]
    for idx, row in enumerate(all_rows[:25]):
        lowered = [c.strip().lower() for c in row]
        if any(k in col for col in lowered for k in ("timestamp", "date", "time")):
            if len(row) >= 2:
                return [c.strip() for c in row], all_rows[idx + 1 :]
    raise ValueError(f"Could not detect a timestamp header row in {csv_path}")


def _col_index(headers: list[str], candidates: tuple[str, ...]) -> int | None:
    lowered = [h.lower() for h in headers]
    for cand in candidates:
        for idx, name in enumerate(lowered):
            if cand in name:
                return idx
    return None


def audit_csv(csv_path: Path) -> dict[str, Any]:
    """Run ISO 50006 P10 baseload & zero-export curtailment diagnostics on a CSV file."""
    headers, raw_rows = _find_header_and_rows(csv_path)

    ts_idx = _col_index(headers, ("timestamp", "datetime"))
    date_idx = _col_index(headers, ("date",)) if ts_idx is None else None
    time_idx = _col_index(headers, ("time",)) if ts_idx is None else None
    grid_idx = _col_index(headers, ("grid_import", "grid", "total_load", "load"))
    solar_idx = _col_index(headers, ("solar_gen", "solar_pv", "solar", "pv_actual"))
    pot_idx = _col_index(headers, ("pv_potential", "potential", "clear_sky"))

    if grid_idx is None:
        raise ValueError(f"No grid/load column found in headers: {headers}")

    is_kwh_unit = "kwh" in headers[grid_idx].lower()
    records: list[tuple[datetime, float, float, float]] = []

    for row in raw_rows:
        if len(row) <= grid_idx:
            continue
        if ts_idx is not None:
            ts = _parse_ts(row[ts_idx])
        elif date_idx is not None and time_idx is not None:
            ts = _parse_ts(f"{row[date_idx].strip()} {row[time_idx].strip()}")
        else:
            ts = None
        if ts is None:
            continue
        try:
            grid = max(0.0, float(row[grid_idx]))
            solar = max(0.0, float(row[solar_idx])) if solar_idx is not None and len(row) > solar_idx and row[solar_idx].strip() else 0.0
            pot = max(solar, float(row[pot_idx])) if pot_idx is not None and len(row) > pot_idx and row[pot_idx].strip() else solar
        except ValueError:
            continue
        records.append((ts, grid, solar, pot))

    if len(records) < 24:
        raise ValueError("CSV must contain at least 24 valid interval rows.")

    # Detect step duration in hours
    deltas = [
        (records[i][0] - records[i - 1][0]).total_seconds() / 3600.0
        for i in range(1, min(len(records), 48))
        if records[i][0] > records[i - 1][0]
    ]
    step_hr = sorted(deltas)[len(deltas) // 2] if deltas else 1.0
    scale_to_kw = (1.0 / step_hr) if (is_kwh_unit and step_hr > 0) else 1.0

    # Normalize to kW
    norm = [(ts, g * scale_to_kw, s * scale_to_kw, p * scale_to_kw) for ts, g, s, p in records]
    peak_grid_kw = max(g for _, g, _, _ in norm)
    curtail_threshold_kw = 0.05 * peak_grid_kw

    # Synthetic P95 hourly clear-sky fallback if no explicit potential column
    if pot_idx is None and solar_idx is not None:
        by_hour: dict[int, list[float]] = defaultdict(list)
        for ts, _, s, _ in norm:
            by_hour[ts.hour].append(s)
        p95_by_hour = {hr: _percentile(vals, 95.0) for hr, vals in by_hour.items()}
        norm = [(ts, g, s, max(s, p95_by_hour[ts.hour])) for ts, g, s, _ in norm]

    total_load_kwh = 0.0
    solar_actual_kwh = 0.0
    curtailment_kwh = 0.0
    fault_kwh = 0.0
    fault_by_day: dict[str, float] = defaultdict(float)
    off_hour_loads_kw: list[float] = []

    for ts, g, s, p in norm:
        load_kw = g + s
        total_load_kwh += load_kw * step_hr
        solar_actual_kwh += s * step_hr
        gap_kw = max(0.0, p - s)
        if gap_kw > 0.0:
            if g <= curtail_threshold_kw:
                curtailment_kwh += gap_kw * step_hr
            else:
                loss = gap_kw * step_hr
                fault_kwh += loss
                fault_by_day[ts.strftime("%Y-%m-%d")] += loss
        if ts.hour >= 22 or ts.hour <= 5 or ts.weekday() == 6:
            off_hour_loads_kw.append(load_kw)

    p10_floor_kw = _percentile(off_hour_loads_kw, 10.0)
    phantom_waste_kwh = sum(max(0.0, kw - p10_floor_kw) * step_hr for kw in off_hour_loads_kw)
    top_fault_days = [
        {"date": d, "loss_kwh": round(v, 2)}
        for d, v in sorted(fault_by_day.items(), key=lambda kv: kv[1], reverse=True)[:5]
        if v > 0
    ]

    return {
        "file": csv_path.name,
        "intervals": len(norm),
        "interval_minutes": round(step_hr * 60.0),
        "peak_grid_import_kw": round(peak_grid_kw, 2),
        "total_load_kwh": round(total_load_kwh, 2),
        "solar_generated_kwh": round(solar_actual_kwh, 2),
        "zero_export_curtailment_kwh": round(curtailment_kwh, 2),
        "probable_fault_or_soiling_kwh": round(fault_kwh, 2),
        "iso50006_p10_offhour_floor_kw": round(p10_floor_kw, 2),
        "iso50006_phantom_waste_kwh": round(phantom_waste_kwh, 2),
        "top_5_fault_days": top_fault_days,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="MIT-licensed C&I solar curtailment & ISO 50006 P10 phantom load CLI."
    )
    parser.add_argument("csv_file", type=Path, help="Path to commercial utility meter CSV")
    parser.add_argument("--json", action="store_true", help="Output machine-readable JSON")
    args = parser.parse_args(argv)

    result = audit_csv(args.csv_file)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"=== Solar & BESS Pre-Feasibility Audit: {result['file']} ===")
        print(f"Intervals           : {result['intervals']} ({result['interval_minutes']}-min step)")
        print(f"Peak Grid Import    : {result['peak_grid_import_kw']} kW")
        print(f"Total Site Load     : {result['total_load_kwh']} kWh")
        print(f"Solar Generated     : {result['solar_generated_kwh']} kWh")
        print(f"Zero-Export Clipped : {result['zero_export_curtailment_kwh']} kWh")
        print(f"Probable Fault/Soil : {result['probable_fault_or_soiling_kwh']} kWh")
        print(f"ISO 50006 P10 Floor : {result['iso50006_p10_offhour_floor_kw']} kW")
        print(f"Off-Hour Waste      : {result['iso50006_phantom_waste_kwh']} kWh")
        if result["top_5_fault_days"]:
            top = ", ".join(f"{d['date']} ({d['loss_kwh']} kWh)" for d in result["top_5_fault_days"])
            print(f"Top Fault Dates     : {top}")
        print("Full 7-size LFP BESS DCF & 8,760h Studio -> https://loadverify.vercel.app/studio")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
