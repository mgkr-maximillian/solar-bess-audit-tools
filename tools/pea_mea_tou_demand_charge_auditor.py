#!/usr/bin/env python3
"""Thailand PEA / MEA TOU Demand Charge & 1C vs 0.5C LFP BESS Peak-Shaving Screener (MIT License).

Screens commercial and industrial factory Peak Demand savings under Thailand PEA/MEA
TOU Type 3/4 tariffs (22-33 kV: 132.93 THB/kW/month, On-Peak ~4.18 THB/kWh, Off-Peak ~2.60 THB/kWh).
Compares 0.5C (2-hour) vs 1.0C (1-hour) LFP BESS 10-year DCF NPV with 2.0%/yr degradation.

Need full 8,760-hour AMR meter ingestion (Buddhist Era 2569 -> 2026) + 7-size BESS sweep?
- Free 8,760h Browser RAM Studio (zero retention):
  https://loadverify.vercel.app/tools/pea-tou-bess-thailand?utm_source=github_opensource&utm_medium=cli&utm_campaign=pea_tou_screener
- 2-Page Board PDF + 8,760h Dispatch CSV (990 THB one-time via PromptPay / Card):
  https://loadverify.vercel.app/pricing?currency=THB&utm_source=github_opensource&utm_medium=cli&utm_campaign=pea_tou_screener
"""

from __future__ import annotations

import argparse
import json


def compute_10yr_npv_thb(
    capex_thb: float,
    year1_savings_thb: float,
    discount_rate: float = 0.08,
    degradation: float = 0.02,
    om_rate: float = 0.015,
) -> float:
    npv = -capex_thb
    annual_om = capex_thb * om_rate
    for yr in range(1, 11):
        gross = year1_savings_thb * ((1.0 - degradation) ** (yr - 1))
        npv += (gross - annual_om) / ((1.0 + discount_rate) ** yr)
    return npv


def evaluate_crate(
    peak_shave_kw: float,
    c_rate: float,
    demand_charge_thb: float = 132.93,
    tou_spread_thb: float = 1.58,
    capex_thb_per_kwh: float = 8600.0,
) -> dict[str, float]:
    energy_kwh = max(50.0, round((peak_shave_kw / c_rate) / 50.0) * 50.0)
    power_kw = energy_kwh * c_rate
    capex = energy_kwh * capex_thb_per_kwh
    annual_demand = peak_shave_kw * demand_charge_thb * 12.0
    annual_arb = energy_kwh * 0.85 * 0.88 * tou_spread_thb * 250.0
    yr1 = annual_demand + annual_arb
    net_yr1 = max(1.0, yr1 - capex * 0.015)
    return {
        "c_rate": c_rate,
        "energy_kwh": energy_kwh,
        "power_kw": power_kw,
        "capex_thb": round(capex, 2),
        "yr1_savings_thb": round(yr1, 2),
        "payback_yr": round(capex / net_yr1, 2),
        "npv_10yr_thb": round(compute_10yr_npv_thb(capex, yr1), 2),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="PEA/MEA TOU LFP BESS Peak-Shaving Screener")
    parser.add_argument("--peak-shave-kw", type=float, default=120.0)
    parser.add_argument("--demand-thb", type=float, default=132.93)
    parser.add_argument("--tou-spread-thb", type=float, default=1.58)
    parser.add_argument("--capex-thb-kwh", type=float, default=8600.0)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    results = [
        evaluate_crate(
            args.peak_shave_kw,
            c_rate,
            demand_charge_thb=args.demand_thb,
            tou_spread_thb=args.tou_spread_thb,
            capex_thb_per_kwh=args.capex_thb_kwh,
        )
        for c_rate in (0.5, 1.0)
    ]
    if args.json:
        print(json.dumps(results, indent=2))
        return
    print(f"PEA/MEA TOU Screening | Target Peak Shave: {args.peak_shave_kw:.0f} kW | Demand: {args.demand_thb:.2f} THB/kW-mo")
    for res in results:
        print(
            f"{res['c_rate']:.1f}C | {res['energy_kwh']:6.0f} kWh / {res['power_kw']:5.0f} kW | "
            f"CAPEX: {res['capex_thb']:10,.0f} THB | Yr1: {res['yr1_savings_thb']:9,.0f} THB | "
            f"Payback: {res['payback_yr']:4.1f} yr | 10y NPV: {res['npv_10yr_thb']:10,.0f} THB"
        )
    print("Full 8,760h meter audit + 2-Page Board PDF (990 THB one-time): https://loadverify.vercel.app/pricing?currency=THB")


if __name__ == "__main__":
    main()
