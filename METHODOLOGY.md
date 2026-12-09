# LoadVerify — Open Engineering Methodology & Physics Reference

> **Scope Statement:** [LoadVerify](https://loadverify.vercel.app) is an independent pre-feasibility and forensic sanity-check workbench for commercial & industrial (C&I) solar PV and LFP battery storage screening. It is designed for rapid preliminary vetting—not as a PE-stamped electrical design.

---

## 1. Universal Messy Meter Ingestion (Stateless RAM)

Industrial utility meter exports arrive in dozens of formats (PEA/MEA 15-minute AMR `.xlsx`, California PG&E Green Button `.csv`, German semicolon RLM Lastgang `.csv`, UK Half-Hourly `.csv`). LoadVerify's parser normalizes raw files strictly in volatile server RAM with zero disk or database persistence:

- **Metadata Header Skipping:** Automatically detects the true data header row even when utility exports prepend 5–20 rows of meter IDs, contract numbers, or blank lines.
- **Interval Normalization:** Detects 15-minute, 30-minute, or 60-minute steps, converts interval `kWh` to average `kW` demand (`kW = kWh / interval_hours`), and aggregates cleanly to an 8,760-hour annual profile.
- **Grid-Only Support:** Automatically handles factories without rooftop solar PV so teams can still run standalone peak-shaving and ISO 50006 baseload audits.

Test any of the open CSV files in [`data/`](data/) directly at **[loadverify.vercel.app/studio?tab=import](https://loadverify.vercel.app/studio?tab=import)**.

---

## 2. Zero-Export Curtailment vs. Inverter/String Fault Isolation

On commercial rooftops fitted with zero-export relays, normal weekend throttling often looks identical to an inverter malfunction on monthly totals. LoadVerify separates the two using concurrent utility grid import:

```text
Gap_t = max(0, PV_potential_t - PV_actual_t)

If Gap_t > 0 AND Grid_Import_t <= 0.05 * Peak_Grid_Import:
    -> True Zero-Export Curtailment (recoverable via BESS shifting)
Else If Gap_t > 0 AND Grid_Import_t > 0.05 * Peak_Grid_Import:
    -> Probable Inverter Trip, String Fault, or Heavy Soiling
```

When an export lacks an irradiance or clear-sky reference column, LoadVerify builds a synthetic rolling **P95 clear-sky envelope** from the facility's own historical solar output and surfaces the **Top-5 Fault Dates** ranked by MWh shortfall for O&M inspection.

- Free online tool: [Zero-Export Curtailment vs. Inverter Fault Analyzer](https://loadverify.vercel.app/tools/solar-curtailment-analyzer)

---

## 3. ISO 50006 P10 Off-Hour Phantom Load Baseline

Before committing battery CAPEX, factories should eliminate avoidable idle consumption (compressed-air leaks, forgotten shift lighting, idle chillers). Following ISO 50006 energy-baseline principles, LoadVerify benchmarks off-hour intervals (`22:00–05:59` daily plus all Sunday hours) against the plant's own empirical **10th percentile (P10)** off-hour floor:

```text
OffHours = { t : hour(t) in [22..23, 0..5] OR weekday(t) == Sunday }
Baseline_P10 = Percentile_10(Load_t for t in OffHours)
Phantom_Waste_kWh = sum(max(0, Load_t - Baseline_P10) for t in OffHours)
```

Using P10 instead of the absolute minimum avoids distortion from rare blackout/shutdown hours while proving the plant already operates safely at that lower floor.

- Free online tool: [ISO 50006 P10 Phantom Load Calculator](https://loadverify.vercel.app/tools/iso-50006-phantom-load)

---

## 4. Configurable C-Rate LFP BESS Dispatch & 10-Year DCF

LoadVerify evaluates 7 candidate LFP battery capacities (`0, 100, 250, 500, 750, 1,000, 1,500 kWh`) across all 8,760 hourly rows with decoupled PCS inverter power and compounding annual degradation:

| Parameter | Default | Configurable Range / Options |
|---|---|---|
| PCS Inverter C-Rate | `0.5C` (2-hr) | `0.25C` (4-hr), `0.5C` (2-hr), `1.0C` (1-hr) (`PCS_kW = kWh * c_rate`) |
| AC-AC Round-Trip Efficiency | `88%` | Applied symmetrically across charge/discharge (`sqrt(0.88)`) |
| Usable SoC Window | `10%–95%` (`85% DoD`) | Enforced every hour inside the dispatch loop |
| Annual Capacity Degradation | `2.0%/yr` | Configurable `0.0%–5.0%/yr` compounding across Year 1–10 cash flows |
| Annual Preventive O&M | `1.5%` of CAPEX | Deducted annually inside the 10-year DCF |
| Monthly Peak-Shaving Solver | 10-step bisection | Solves lowest sustainable monthly peak ceiling `kW` across all 12 months |
| Carbon Factor | `0.45 kgCO2e/kWh` | Applied to net recovered solar energy |

### 10-Year Discounted Cash Flow (NPV & IRR)

```text
CF_t = Annual_Savings_Y1 * (1 - deg)^(t - 1) - (0.015 * CAPEX)
NPV  = -CAPEX + sum(CF_t / (1 + WACC)^t for t = 1..10)
```

- Free online tools:
  - [Commercial LFP BESS Sizing & 10-Year NPV Calculator](https://loadverify.vercel.app/tools/bess-sizing-calculator)
  - [0.25C vs. 0.5C vs. 1.0C C-Rate Comparison Calculator](https://loadverify.vercel.app/tools/bess-c-rate-comparison-025c-05c-1c)
  - [8,760-Hour BESS Dispatch CSV Generator](https://loadverify.vercel.app/tools/solar-bess-8760-dispatch-csv-generator)
  - [Thailand PEA / MEA TOU Factory BESS Calculator (THB)](https://loadverify.vercel.app/tools/pea-tou-bess-thailand)

---

## 5. Regional C&I Tariff Quick Reference

- **Thailand (PEA / MEA TOU):** On-Peak Mon–Fri `09:00–22:00` (`฿132.93/kW-mo` Demand Charge for Type 3/4), Off-Peak nights + Sat/Sun. Open Studio pre-configured in Thai + THB: [loadverify.vercel.app/studio?preset=lfp2026&lang=th&currency=THB](https://loadverify.vercel.app/studio?preset=lfp2026&lang=th&currency=THB)
- **California (NEM 3.0 / NBT):** Low midday solar export credit paired with `16:00–21:00` TOU & demand charges. Calculator: [/tools/california-nem3-commercial-bess-roi](https://loadverify.vercel.app/tools/california-nem3-commercial-bess-roi)
- **UK (Half-Hourly HH / G100):** `16:00–19:00` DUoS Red Band peak charges & G100 export caps. Calculator (GBP): [/tools/uk-half-hourly-meter-bess-calculator](https://loadverify.vercel.app/tools/uk-half-hourly-meter-bess-calculator)
- **Germany / EU (RLM Lastgang):** 15-minute semicolon CSV metering with annual `Leistungspreis`. Calculator (EUR): [/tools/germany-gewerbespeicher-peak-shaving-rechner](https://loadverify.vercel.app/tools/germany-gewerbespeicher-peak-shaving-rechner)
- **Australia (NEM / DNSP Zero-Export):** 30-minute demand tariffs + export-limiting relays. Calculator (AUD): [/tools/australia-commercial-solar-bess-calculator](https://loadverify.vercel.app/tools/australia-commercial-solar-bess-calculator)
- **Malaysia (TNB MD) & Singapore:** High Maximum Demand penalties on commercial tariffs. Calculator (MYR/SGD): [/tools/malaysia-tnb-md-solar-bess-calculator](https://loadverify.vercel.app/tools/malaysia-tnb-md-solar-bess-calculator)
