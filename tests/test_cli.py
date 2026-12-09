"""Unit tests for the MIT-licensed solar_bess_audit_cli reference implementation."""

from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))

from tools.solar_bess_audit_cli import audit_csv


def test_demo_factory_8760h_audit():
    res = audit_csv(REPO_ROOT / "data" / "demo_factory_8760h.csv")
    assert res["intervals"] == 8760
    assert res["interval_minutes"] == 60
    assert res["zero_export_curtailment_kwh"] > 0
    assert res["probable_fault_or_soiling_kwh"] > 0
    assert res["iso50006_phantom_waste_kwh"] > 0
    assert len(res["top_5_fault_days"]) > 0


def test_thailand_pea_tou_15min_sample():
    res = audit_csv(REPO_ROOT / "data" / "thailand_pea_tou_15min_sample.csv")
    assert res["intervals"] == 672
    assert res["interval_minutes"] == 15
    assert res["zero_export_curtailment_kwh"] > 0
    assert res["probable_fault_or_soiling_kwh"] > 0


def test_california_nem3_and_grid_only_samples():
    ca = audit_csv(REPO_ROOT / "data" / "california_nem3_greenbutton_sample.csv")
    assert ca["intervals"] == 672
    assert ca["interval_minutes"] == 15
    assert ca["solar_generated_kwh"] > 0

    grid = audit_csv(REPO_ROOT / "data" / "grid_only_peak_shaving_sample.csv")
    assert grid["intervals"] == 168
    assert grid["solar_generated_kwh"] == 0
    assert grid["iso50006_phantom_waste_kwh"] > 0
