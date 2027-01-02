# Solar PV & LFP BESS Engineering Reference + 8,760h Factory Sample Dataset

[![Live Web Studio](https://img.shields.io/badge/Live_Studio-LoadVerify-0F5255?style=for-the-badge)](https://loadverify.vercel.app/studio)
[![Free Calculators](https://img.shields.io/badge/37_Free_Calculators-Explore-0A0D0E?style=for-the-badge)](https://loadverify.vercel.app/tools)
[![Board PDF Pass](https://img.shields.io/badge/Board_PDF_Pass-$29_%2F_990_THB-0F5255?style=for-the-badge)](https://loadverify.vercel.app/pricing)
[![Zero Retention](https://img.shields.io/badge/Privacy-Zero--Retention_RAM-10B981?style=for-the-badge)](https://loadverify.vercel.app/privacy)
[![Facebook Community](https://img.shields.io/badge/Facebook-loadverify-1877F2?style=for-the-badge)](https://www.facebook.com/loadverify)

Open engineering reference, deterministic solar/BESS diagnostic equations, MIT Python CLI utilities, and a realistic **8,760-hour commercial factory load & solar interval dataset** (`data/demo_factory_8760h.csv`) maintained by **[LoadVerify](https://loadverify.vercel.app)** — an independent, zero-retention browser workbench for Solar EPCs, industrial energy auditors, and facility engineers.

![LoadVerify Playable 10-Device Microgrid Sandbox](assets/02-grid-sandbox-game.png)

---

## Benchmarks, Comparisons, Pricing & Engineering Shorts

- **Direct Pricing & Board PDF Pass ($29 / ฿990 one-time):** [loadverify.vercel.app/pricing](https://loadverify.vercel.app/pricing) — Export a White-Label 2-Page Board PDF + 8,760h Dispatch CSV via Stripe PromptPay QR or Card with no subscription.
- **Software Comparisons:** [loadverify.vercel.app/compare](https://loadverify.vercel.app/compare) — Side-by-side comparison vs. HOMER Pro, PVsyst, Energy Toolbase, HelioScope, and Excel.
- **2026 Global C&I Tariff Benchmarks:** [loadverify.vercel.app/benchmarks](https://loadverify.vercel.app/benchmarks) — Global commercial & industrial utility TOU rates and demand charge benchmarks.
- **Reproducible 8,760h Case Studies:** [loadverify.vercel.app/case-studies](https://loadverify.vercel.app/case-studies) — Reproducible 8,760-hour solar curtailment and LFP BESS benchmark case studies.
- **Daily Engineering YouTube Shorts:** [youtube.com/@LoadVerify](https://www.youtube.com/@LoadVerify) — Concise, non-slop engineering Shorts on solar curtailment forensics, ISO 50006, and BESS sizing.

---

## Try the Free Online Engineering Tools (No Signup · Zero Data Retention)

<!-- AUTO-SYNC-CALCULATORS:START -->
| Tool / Calculator | Direct Link |
|---|---|
| **8,760h Audit Studio (CSV / Excel)** | [loadverify.vercel.app/studio](https://loadverify.vercel.app/studio) |
| **Playable 10-Device Microgrid Sandbox** | [loadverify.vercel.app/#sandbox](https://loadverify.vercel.app/#sandbox) |
| **BESS Sizing & 10-Year NPV Calculator** | [/tools/bess-sizing-calculator](https://loadverify.vercel.app/tools/bess-sizing-calculator) |
| **Zero-Export Solar Curtailment vs. Inverter Fault Analyzer** | [/tools/solar-curtailment-analyzer](https://loadverify.vercel.app/tools/solar-curtailment-analyzer) |
| **Commercial Peak Demand Shaving Calculator** | [/tools/peak-shaving-calculator](https://loadverify.vercel.app/tools/peak-shaving-calculator) |
| **ISO 50006 P10 Off-Hour Phantom Load Calculator** | [/tools/iso-50006-phantom-load](https://loadverify.vercel.app/tools/iso-50006-phantom-load) |
| **Free Browser Alternative to HOMER Pro & PVsyst for C&I BESS** | [/tools/homer-pro-free-alternative](https://loadverify.vercel.app/tools/homer-pro-free-alternative) |
| **เครื่องมือคำนวณแบตเตอรี่โซลาร์เซลล์โรงงาน (PEA / MEA TOU)** | [/tools/pea-tou-bess-thailand](https://loadverify.vercel.app/tools/pea-tou-bess-thailand) |
| **Zero-Export Solar Inverter Clipping Calculator** | [/tools/zero-export-solar-calculator](https://loadverify.vercel.app/tools/zero-export-solar-calculator) |
| **Commercial Battery Storage Payback & IRR Calculator** | [/tools/bess-payback-calculator](https://loadverify.vercel.app/tools/bess-payback-calculator) |
| **Commercial EV Fleet Charging + Solar + BESS Simulator** | [/tools/ev-fleet-microgrid-simulator](https://loadverify.vercel.app/tools/ev-fleet-microgrid-simulator) |
| **Cold Storage Warehouse Solar + BESS Blackout Calculator** | [/tools/cold-storage-solar-bess](https://loadverify.vercel.app/tools/cold-storage-solar-bess) |
| **Free 15-Minute Utility Meter CSV & Excel Load Profile Analyzer** | [/tools/15-minute-interval-data-analyzer](https://loadverify.vercel.app/tools/15-minute-interval-data-analyzer) |
| **คำนวณจุดคุ้มทุนโซลาร์เซลล์โรงงาน + แบตเตอรี่ LFP (คืนทุนกี่ปี)** | [/tools/solar-bess-roi-thailand](https://loadverify.vercel.app/tools/solar-bess-roi-thailand) |
| **คำนวณแบตเตอรี่โซลาร์ BESS โรงงานเขต กฟน. (MEA TOU)** | [/tools/mea-tou-bess-bangkok-factory](https://loadverify.vercel.app/tools/mea-tou-bess-bangkok-factory) |
| **Industrial Microgrid & Blackout Backup BESS Sizing Calculator** | [/tools/industrial-microgrid-bess-calculator](https://loadverify.vercel.app/tools/industrial-microgrid-bess-calculator) |
| **California NEM 3.0 Commercial Solar + BESS Arbitrage Calculator** | [/tools/california-nem3-commercial-bess-roi](https://loadverify.vercel.app/tools/california-nem3-commercial-bess-roi) |
| **Australia Commercial Solar + BESS Demand Tariff Calculator (AUD)** | [/tools/australia-commercial-solar-bess-calculator](https://loadverify.vercel.app/tools/australia-commercial-solar-bess-calculator) |
| **LFP BESS Degradation & Levelized Cost of Storage (LCOS) Calculator** | [/tools/lfp-bess-degradation-lcos-calculator](https://loadverify.vercel.app/tools/lfp-bess-degradation-lcos-calculator) |
| **คำนวณลดค่าความต้องการพลังไฟฟ้าสูงสุด (Peak Demand) โรงงานไทย** | [/tools/factory-peak-shaving-thailand-calculator](https://loadverify.vercel.app/tools/factory-peak-shaving-thailand-calculator) |
| **Factory Peak Demand Charge & Load Factor Audit Calculator** | [/tools/factory-demand-charge-audit-calculator](https://loadverify.vercel.app/tools/factory-demand-charge-audit-calculator) |
| **Solar EPC Bankable BESS Financial Model & White-Label PDF Generator** | [/tools/solar-epc-white-label-bess-proposal](https://loadverify.vercel.app/tools/solar-epc-white-label-bess-proposal) |
| **Hospital & Data Center BESS Peak Shaving + Resilience Calculator** | [/tools/data-center-hospital-bess-peak-shaving](https://loadverify.vercel.app/tools/data-center-hospital-bess-peak-shaving) |
| **Malaysia (TNB) & Singapore C&I Solar + BESS Maximum Demand Calculator** | [/tools/malaysia-tnb-md-solar-bess-calculator](https://loadverify.vercel.app/tools/malaysia-tnb-md-solar-bess-calculator) |
| **Commercial Zero-Export Limiter & Solar Clipping Loss Audit** | [/tools/solar-zero-export-limiter-loss-audit](https://loadverify.vercel.app/tools/solar-zero-export-limiter-loss-audit) |
| **ISO 50001 / ISO 50006 Industrial Energy Baseline & Standby Audit** | [/tools/iso-50001-industrial-baseload-audit](https://loadverify.vercel.app/tools/iso-50001-industrial-baseload-audit) |
| **Fast Browser Alternative to PVsyst for C&I Solar + BESS Pre-Feasibility** | [/tools/pvsyst-bess-alternative-browser](https://loadverify.vercel.app/tools/pvsyst-bess-alternative-browser) |
| **0.25C vs. 0.5C vs. 1.0C Commercial LFP BESS C-Rate Calculator** | [/tools/bess-c-rate-comparison-025c-05c-1c](https://loadverify.vercel.app/tools/bess-c-rate-comparison-025c-05c-1c) |
| **UK Half-Hourly (HH) Meter Commercial Solar + BESS Calculator (GBP)** | [/tools/uk-half-hourly-meter-bess-calculator](https://loadverify.vercel.app/tools/uk-half-hourly-meter-bess-calculator) |
| **Germany & EU Commercial BESS Peak Shaving Calculator (Gewerbespeicher · EUR)** | [/tools/germany-gewerbespeicher-peak-shaving-rechner](https://loadverify.vercel.app/tools/germany-gewerbespeicher-peak-shaving-rechner) |
| **ตรวจสอบกันย้อนโซลาร์เซลล์โรงงาน (Zero-Export) แยกไฟตกจากอินเวอร์เตอร์** | [/tools/zero-export-solar-thailand-audit](https://loadverify.vercel.app/tools/zero-export-solar-thailand-audit) |
| **8,760-Hour BESS Dispatch CSV & Hourly SoC Profile Generator** | [/tools/solar-bess-8760-dispatch-csv-generator](https://loadverify.vercel.app/tools/solar-bess-8760-dispatch-csv-generator) |
| **Texas ERCOT 4CP Commercial Battery Peak Shaving Calculator** | [/tools/texas-ercot-4cp-commercial-bess-calculator](https://loadverify.vercel.app/tools/texas-ercot-4cp-commercial-bess-calculator) |
| **India C&I Time-of-Day (ToD) Tariff Solar + BESS Calculator** | [/tools/india-ci-tod-tariff-solar-bess-calculator](https://loadverify.vercel.app/tools/india-ci-tod-tariff-solar-bess-calculator) |
| **Vietnam (EVN) Industrial Park Solar + BESS TOU Calculator (VND)** | [/tools/vietnam-evn-industrial-solar-bess-calculator](https://loadverify.vercel.app/tools/vietnam-evn-industrial-solar-bess-calculator) |
| **สร้างรายงาน PDF เสนอบอร์ดและผู้บริหาร โซลาร์ + แบตเตอรี่ BESS โรงงาน (฿990)** | [/tools/thailand-bess-board-pdf-proposal-generator](https://loadverify.vercel.app/tools/thailand-bess-board-pdf-proposal-generator) |
| **เครื่องมือแปลงไฟล์มิเตอร์ AMR กฟภ./กฟน. พ.ศ. 2569 เป็น 8,760 ชม.** | [/tools/thailand-pea-mea-amr-buddhist-era-csv-converter](https://loadverify.vercel.app/tools/thailand-pea-mea-amr-buddhist-era-csv-converter) |
| **คำนวณค่าไฟ Ft + TOU โรงงานไทย 2569 และจุดคุ้มทุน BESS** | [/tools/thailand-factory-ft-tou-tariff-bess-calculator](https://loadverify.vercel.app/tools/thailand-factory-ft-tou-tariff-bess-calculator) |
| **ทางเลือกแทน HOMER Pro และ PVsyst สำหรับทีม Solar EPC ไทย** | [/tools/homer-pro-pvsyst-alternative-thailand](https://loadverify.vercel.app/tools/homer-pro-pvsyst-alternative-thailand) |
<!-- AUTO-SYNC-CALCULATORS:END -->

> Live automated health checks & synced tool index: see [LIVE_STATUS.md](LIVE_STATUS.md) · Live 24/7 Uptime Graph: [stats.uptimerobot.com/1IgB8Oygwe](https://stats.uptimerobot.com/1IgB8Oygwe) · Direct Pricing: [loadverify.vercel.app/pricing](https://loadverify.vercel.app/pricing) · Open Dataset Portal: [loadverify.vercel.app/datasets](https://loadverify.vercel.app/datasets) · Free Embeddable EPC Widget: [loadverify.vercel.app/embed/bess-sizing-calculator](https://loadverify.vercel.app/embed/bess-sizing-calculator) · RSS Feed: [loadverify.vercel.app/feed.xml](https://loadverify.vercel.app/feed.xml).

---

## Deterministic Engineering Methodology

### 1. Zero-Export Curtailment vs. Inverter/String Fault Isolation
```text
Gap_t = max(0, PV_potential_t - PV_actual_t)
If Grid_Import_t <= 0.05 * Peak_Grid_Import -> Real Zero-Export Curtailment
Else                                        -> Probable Inverter/String Fault or Soiling
```

### 2. ISO 50006 P10 Off-Hour Phantom Load Baseline
```text
OffHours = (22:00..05:59 daily) U (all Sunday hours)
Phantom_Waste_kWh = sum(max(0, Load_t - Percentile_10(OffHours)))
```

### 3. Configurable C-Rate LFP BESS Peak-Shaving & 10-Year DCF
- **Round-Trip Efficiency:** `88%` · **Usable Window:** `10%–95% SoC (85% DoD)` · **PCS C-Rate:** `0.25C / 0.5C / 1.0C` (`default 0.5C`)
- **Annual Capacity Degradation:** Configurable `0.0%–5.0%/yr` (`default 2.0%/yr`) · **Annual O&M:** `1.5% of CAPEX` · **Carbon Factor:** `0.45 kgCO2e/kWh`
- **Monthly Peak Solver:** 10-step bisection peak shaving across 7 candidate sizes (`0` to `1,500 kWh`), with full **8,760-hour optimal BESS Dispatch CSV** export in RAM.
- Full equations & regional tariff guide: see **[METHODOLOGY.md](METHODOLOGY.md)**.

![LoadVerify 8760h Audit Studio Verdict](assets/03-studio-verdict-lfp2026.png)
![LoadVerify BESS Peak Shaving and 10-Year NPV](assets/04-studio-bess-financials.png)

---

## Quickstart: 5 MIT Open-Source Python Diagnostics CLIs (Zero Dependencies)

Run deterministic curtailment isolation, ISO 50006 P10 standby detection, Thailand PEA/MEA TOU peak-shaving screening, Germany RLM 15-min parsing, and California NEM 3.0 Green Button analysis using pure Python 3 standard library:

```bash
git clone https://github.com/mgkr-maximillian/solar-bess-audit-tools.git
cd solar-bess-audit-tools

# 1. Full Solar Curtailment + ISO 50006 CLI
python tools/solar_bess_audit_cli.py data/demo_factory_8760h.csv

# 2. Thailand PEA / MEA TOU Demand Charge (132.93 THB/kW) 1C vs 0.5C Screener
python tools/pea_mea_tou_demand_charge_auditor.py --peak-shave-kw 120

# 3. ISO 50006 P10 Night & Sunday Standby Phantom Load Detector
python tools/iso50006_p10_phantom_load_detector.py data/demo_factory_8760h.csv

# 4. Germany RLM 15-Minute Semicolon CSV & Leistungspreis Screener
python tools/germany_rlm_15min_leistungspreis_parser.py path/to/rlm_lastgang.csv --leistungspreis 140

# 5. California NEM 3.0 Green Button Split Date/Time Screener
python tools/california_nem3_greenbutton_bess_screener.py data/california_nem3_greenbutton_sample.csv
```

- Interactive GitHub Pages Reference Portal: **[mgkr-maximillian.github.io/solar-bess-audit-tools](https://mgkr-maximillian.github.io/solar-bess-audit-tools/)**

---

## Included Open Datasets (`data/`)
All sample datasets are MIT-licensed and ready to drop directly into **[LoadVerify Audit Studio](https://loadverify.vercel.app/studio?tab=import)** (processed strictly in volatile RAM with zero retention) or your own Python/Pandas notebooks:

| File | Description | Use Case |
|---|---|---|
| [`data/demo_factory_8760h.csv`](data/demo_factory_8760h.csv) | Full 8,760-hour C&I factory profile with Sunday zero-export clipping, overnight phantom load, and a 5-day July inverter/string fault | Complete annual forensic & 7-size BESS DCF audit |
| [`data/thailand_pea_tou_15min_sample.csv`](data/thailand_pea_tou_15min_sample.csv) | 15-minute PEA/MEA TOU commercial factory export with utility metadata header rows & Sunday zero-export throttling | Thailand PEA/MEA TOU testing ([Open Thai Studio](https://loadverify.vercel.app/studio?preset=lfp2026&lang=th&currency=THB)) |
| [`data/california_nem3_greenbutton_sample.csv`](data/california_nem3_greenbutton_sample.csv) | 15-minute Green Button commercial interval export with split Date/Time columns & 4–9 PM NEM 3.0 peak spikes | California NEM 3.0 solar + BESS arbitrage |
| [`data/grid_only_peak_shaving_sample.csv`](data/grid_only_peak_shaving_sample.csv) | Grid-only factory hourly load profile (no solar column) with sharp daytime demand peaks and Sunday standby drift | Standalone peak shaving + ISO 50006 P10 audit |

> **Scope:** LoadVerify is an independent pre-feasibility and forensic sanity-check workbench for preliminary screening only—not a PE-stamped electrical design.
> **Official Support & Inquiries:** `loadverify.official@gmail.com` · **Facebook Page:** [facebook.com/loadverify](https://www.facebook.com/loadverify)

## License
Sample datasets and documentation in this repository are released under the **MIT License**.
