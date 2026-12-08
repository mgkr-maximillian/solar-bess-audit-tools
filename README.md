# Solar PV & LFP BESS Engineering Reference + 8,760h Factory Sample Dataset

[![Live Web Studio](https://img.shields.io/badge/Live_Studio-LoadVerify-0F5255?style=for-the-badge)](https://loadverify-six.vercel.app/studio)
[![Free Calculators](https://img.shields.io/badge/12_Free_Calculators-Explore-0A0D0E?style=for-the-badge)](https://loadverify-six.vercel.app/tools)
[![Zero Retention](https://img.shields.io/badge/Privacy-Zero--Retention_RAM-10B981?style=for-the-badge)](https://loadverify-six.vercel.app/privacy)

Open engineering reference, deterministic solar/BESS diagnostic equations, and a realistic **8,760-hour commercial factory load & solar interval dataset** (`data/demo_factory_8760h.csv`) maintained by **[LoadVerify](https://loadverify-six.vercel.app)** — an independent, zero-retention browser workbench for Solar EPCs, industrial energy auditors, and facility engineers.

![LoadVerify Playable 10-Device Microgrid Sandbox](assets/02-grid-sandbox-game.png)

---

## Try the Free Online Engineering Tools (No Signup · Zero Data Retention)

| Tool / Calculator | Direct Link | Best For |
|---|---|---|
| **8,760h Audit Studio (CSV / Excel)** | [loadverify-six.vercel.app/studio](https://loadverify-six.vercel.app/studio) | Upload 15-min or hourly utility meter files in RAM |
| **Playable 10-Device Microgrid Sandbox** | [loadverify-six.vercel.app/#sandbox](https://loadverify-six.vercel.app/#sandbox) | Interactive 6×5 PV/Wind/BESS/EV + IEEE 1547 blackout sim |
| **Commercial LFP BESS Sizing & 10-Yr NPV** | [/tools/bess-sizing-calculator](https://loadverify-six.vercel.app/tools/bess-sizing-calculator) | 0.5C LFP sizing, simple payback & 10-year DCF |
| **Zero-Export Curtailment vs. Inverter Faults** | [/tools/solar-curtailment-analyzer](https://loadverify-six.vercel.app/tools/solar-curtailment-analyzer) | Isolate true zero-export clipping from string drops |
| **Commercial Peak Demand Shaving** | [/tools/peak-shaving-calculator](https://loadverify-six.vercel.app/tools/peak-shaving-calculator) | Monthly utility kW billing cap savings |
| **ISO 50006 P10 Phantom Load Baseline** | [/tools/iso-50006-phantom-load](https://loadverify-six.vercel.app/tools/iso-50006-phantom-load) | Overnight & Sunday standby waste audit |
| **Free Browser Alternative to HOMER Pro** | [/tools/homer-pro-free-alternative](https://loadverify-six.vercel.app/tools/homer-pro-free-alternative) | Rapid C&I screening vs. desktop software |
| **15-Minute Utility Meter CSV Analyzer** | [/tools/15-minute-interval-data-analyzer](https://loadverify-six.vercel.app/tools/15-minute-interval-data-analyzer) | Auto-convert 15-min kWh to kW & skip headers |
| **Zero-Export Inverter Clipping Calculator** | [/tools/zero-export-solar-calculator](https://loadverify-six.vercel.app/tools/zero-export-solar-calculator) | Sunday export limiter ceiling analysis |
| **Commercial BESS Payback & IRR** | [/tools/bess-payback-calculator](https://loadverify-six.vercel.app/tools/bess-payback-calculator) | CFO-ready payback & IRR stress-testing |
| **EV Fleet + Solar + BESS Microgrid** | [/tools/ev-fleet-microgrid-simulator](https://loadverify-six.vercel.app/tools/ev-fleet-microgrid-simulator) | Cap EV fast-charger demand charge spikes |
| **Cold Storage Solar + BESS Resilience** | [/tools/cold-storage-solar-bess](https://loadverify-six.vercel.app/tools/cold-storage-solar-bess) | Cold-chain peak shaving & blackout autonomy |
| **คำนวณแบตโซลาร์โรงงาน PEA / MEA TOU (ไทย)** | [/tools/pea-tou-bess-thailand](https://loadverify-six.vercel.app/tools/pea-tou-bess-thailand) | ลดค่า Demand Charge โรงงานไทย (บาท THB) |
| **คำนวณจุดคุ้มทุนโซลาร์ + แบต LFP 2026 (ไทย)** | [/tools/solar-bess-roi-thailand](https://loadverify-six.vercel.app/tools/solar-bess-roi-thailand) | เช็กคืนทุนกี่ปี & NPV 10 ปี |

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
