"""Tests for NeuroQuant-LOB Day 01: Bivariate Hawkes & VPIN Toxicity Defense."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import numpy as np

REPO_ROOT = Path(__file__).resolve().parent.parent
DAY1_FILE = (
    REPO_ROOT
    / "day_by_day"
    / "day_01_hawkes_vpin_adversarial_mm"
    / "hawkes_vpin_adversarial_mm.py"
)


def _load_day1():
    spec = importlib.util.spec_from_file_location("hawkes_vpin_adversarial_mm", DAY1_FILE)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


def test_ogata_hawkes_matches_analytical_stationary_intensity() -> None:
    mod = _load_day1()
    hp = mod.HawkesParams(mu_buy=8.0, mu_sell=8.0, alpha_self=2.4, alpha_cross=0.6, beta=6.0)
    assert hp.spectral_radius == 0.5
    times, _ = mod.simulate_bivariate_hawkes_ogata(hp, horizon_s=250.0, seed=11)
    emp_rate = len(times) / 250.0
    theo_rate = float(np.sum(hp.theoretical_mean_intensity))
    assert abs(emp_rate - theo_rate) / theo_rate < 0.08


def test_vpin_spikes_during_toxic_regime_and_defense_wins() -> None:
    mod = _load_day1()
    tape = mod.generate_adversarial_tape(horizon_s=120.0, seed=123)
    quiet_vpin = float(np.mean(tape["vpin"][tape["times"] < 35.0]))
    toxic_vpin = float(np.mean(tape["vpin"][(tape["times"] >= 45.0) & (tape["times"] <= 78.0)]))
    assert toxic_vpin > quiet_vpin + 0.15

    res_naive = mod.evaluate_quoter(tape, "naive")
    res_as = mod.evaluate_quoter(tape, "static_as")
    res_vpin = mod.evaluate_quoter(tape, "hawkes_vpin")

    assert res_vpin["final_pnl"] > res_naive["final_pnl"]
    assert res_vpin["final_pnl"] > res_as["final_pnl"]
    assert res_vpin["mean_markout_200ms_ticks"] > res_naive["mean_markout_200ms_ticks"]
    assert res_vpin["max_drawdown"] < res_naive["max_drawdown"]


def test_cuda_adverse_selection_var() -> None:
    mod = _load_day1()
    mc = mod.cuda_adverse_selection_var(n_paths=2000)
    assert mc["aware_mean_pnl"] > mc["naive_mean_pnl"]
    assert mc["aware_var99"] > mc["naive_var99"]
