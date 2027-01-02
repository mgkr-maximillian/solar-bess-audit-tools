from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from pea_mea_tou_demand_charge_auditor import evaluate_crate
from iso50006_p10_phantom_load_detector import analyze_csv
from germany_rlm_15min_leistungspreis_parser import screen_rlm_csv
from california_nem3_greenbutton_bess_screener import screen_green_button


def test_pea_mea_tou_1c_beats_05c_npv():
    r05 = evaluate_crate(120.0, 0.5)
    r10 = evaluate_crate(120.0, 1.0)
    assert r10["capex_thb"] < r05["capex_thb"]
    assert r10["npv_10yr_thb"] > r05["npv_10yr_thb"]


def test_iso50006_p10_detector_on_demo_factory():
    res = analyze_csv(ROOT / "data" / "demo_factory_8760h.csv", off_peak_rate=0.08, interval_hours=1.0)
    assert res["off_hour_intervals"] > 3000
    assert res["p10_baseline_kw"] > 0
    assert res["excess_mwh"] > 0


def test_germany_rlm_semicolon_parser(tmp_path: Path):
    sample = tmp_path / "rlm.csv"
    sample.write_text(
        "Datum;Uhrzeit;Leistung_kW\n"
        "01.01.2026;00:15;120,5\n"
        "01.01.2026;00:30;240,0\n"
        "01.01.2026;00:45;180,25\n",
        encoding="utf-8",
    )
    res = screen_rlm_csv(sample, leistungspreis_eur_kw_yr=140.0, target_shave_pct=15.0)
    assert res["peak_kw"] == 240.0
    assert res["shave_kw"] == 36.0
    assert res["annual_leistungspreis_savings_eur"] == 5040.0


def test_california_nem3_greenbutton_on_sample():
    res = screen_green_button(ROOT / "data" / "california_nem3_greenbutton_sample.csv")
    assert res["max_evening_kw"] > 0
    assert res["year1_total_usd"] > 0
