# Solar PV & LFP BESS Engineering Reference + 8,760h Factory Sample Dataset

[![Live Web Studio](https://img.shields.io/badge/Live_Studio-LoadVerify-0F5255?style=for-the-badge)](https://loadverify-six.vercel.app/studio)
[![Free Calculators](https://img.shields.io/badge/13_Free_Calculators-Explore-0A0D0E?style=for-the-badge)](https://loadverify-six.vercel.app/tools)
[![Zero Retention](https://img.shields.io/badge/Privacy-Zero--Retention_RAM-10B981?style=for-the-badge)](https://loadverify-six.vercel.app/privacy)

Open engineering reference, deterministic solar/BESS diagnostic equations, and a realistic **8,760-hour commercial factory load & solar interval dataset** (`data/demo_factory_8760h.csv`) maintained by **[LoadVerify](https://loadverify-six.vercel.app)** — an independent, zero-retention browser workbench for Solar EPCs, industrial energy auditors, and facility engineers.

![LoadVerify Playable 10-Device Microgrid Sandbox](assets/02-grid-sandbox-game.png)

---

## Try the Free Online Engineering Tools (No Signup · Zero Data Retention)

<!-- AUTO-SYNC-CALCULATORS:START -->
| Tool / Calculator | Direct Link |
|---|---|
| **8,760h Audit Studio (CSV / Excel)** | [loadverify-six.vercel.app/studio](https://loadverify-six.vercel.app/studio) |
| **Playable 10-Device Microgrid Sandbox** | [loadverify-six.vercel.app/#sandbox](https://loadverify-six.vercel.app/#sandbox) |
| **BESS Sizing & 10-Year NPV Calculator** | [/tools/bess-sizing-calculator](https://loadverify-six.vercel.app/tools/bess-sizing-calculator) |
| **Zero-Export Solar Curtailment vs. Inverter Fault Analyzer** | [/tools/solar-curtailment-analyzer](https://loadverify-six.vercel.app/tools/solar-curtailment-analyzer) |
| **Commercial Peak Demand Shaving Calculator** | [/tools/peak-shaving-calculator](https://loadverify-six.vercel.app/tools/peak-shaving-calculator) |
| **ISO 50006 P10 Off-Hour Phantom Load Calculator** | [/tools/iso-50006-phantom-load](https://loadverify-six.vercel.app/tools/iso-50006-phantom-load) |
| **Free Browser Alternative to HOMER Pro & PVsyst for C&I BESS** | [/tools/homer-pro-free-alternative](https://loadverify-six.vercel.app/tools/homer-pro-free-alternative) |
| **เครื่องมือคำนวณแบตเตอรี่โซลาร์เซลล์โรงงาน (PEA / MEA TOU)** | [/tools/pea-tou-bess-thailand](https://loadverify-six.vercel.app/tools/pea-tou-bess-thailand) |
| **Zero-Export Solar Inverter Clipping Calculator** | [/tools/zero-export-solar-calculator](https://loadverify-six.vercel.app/tools/zero-export-solar-calculator) |
| **Commercial Battery Storage Payback & IRR Calculator** | [/tools/bess-payback-calculator](https://loadverify-six.vercel.app/tools/bess-payback-calculator) |
| **Commercial EV Fleet Charging + Solar + BESS Simulator** | [/tools/ev-fleet-microgrid-simulator](https://loadverify-six.vercel.app/tools/ev-fleet-microgrid-simulator) |
| **Cold Storage Warehouse Solar + BESS Blackout Calculator** | [/tools/cold-storage-solar-bess](https://loadverify-six.vercel.app/tools/cold-storage-solar-bess) |
| **Free 15-Minute Utility Meter CSV & Excel Load Profile Analyzer** | [/tools/15-minute-interval-data-analyzer](https://loadverify-six.vercel.app/tools/15-minute-interval-data-analyzer) |
| **คำนวณจุดคุ้มทุนโซลาร์เซลล์โรงงาน + แบตเตอรี่ LFP (คืนทุนกี่ปี)** | [/tools/solar-bess-roi-thailand](https://loadverify-six.vercel.app/tools/solar-bess-roi-thailand) |
| **คำนวณแบตเตอรี่โซลาร์ BESS โรงงานเขต กฟน. (MEA TOU)** | [/tools/mea-tou-bess-bangkok-factory](https://loadverify-six.vercel.app/tools/mea-tou-bess-bangkok-factory) |
<!-- AUTO-SYNC-CALCULATORS:END -->

> Live automated health checks & synced tool index: see [LIVE_STATUS.md](LIVE_STATUS.md).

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

### 3. 0.5C LFP BESS Peak-Shaving & 10-Year DCF NPV
- **Round-Trip Efficiency:** `88%` · **Usable Window:** `10%–95% SoC (85% DoD)` · **C-Rate:** `0.5C (2-hr)`
- **Annual Capacity Fade:** `2.5%/yr` · **Annual O&M:** `1.5% of CAPEX` · **Carbon Factor:** `0.45 kgCO2e/kWh`
- **Monthly Peak Solver:** 10-step bisection peak shaving across 7 candidate sizes (`0` to `1,500 kWh`).

![LoadVerify 8760h Audit Studio Verdict](assets/03-studio-verdict-lfp2026.png)
![LoadVerify BESS Peak Shaving and 10-Year NPV](assets/04-studio-bess-financials.png)

---

## Included Open Dataset (`data/demo_factory_8760h.csv`)
A full synthetic 8,760-hour C&I factory interval dataset containing weekday shifts, Sunday zero-export curtailment spikes, overnight phantom standby load, and an embedded 5-day July inverter/string fault event—ready to test inside **[LoadVerify Audit Studio](https://loadverify-six.vercel.app/studio?tab=import)** or your own Python/Pandas notebooks.

## License
Sample dataset and documentation in this repository are released under the **MIT License**.
