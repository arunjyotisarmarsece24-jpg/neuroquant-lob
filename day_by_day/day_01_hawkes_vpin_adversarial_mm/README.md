# NeuroQuant-LOB — Day 01: Bivariate Hawkes & VPIN Adverse-Selection Defense

- **Date:** 2026-12-02
- **Quant Focus:** Microstructure Point Processes, Ex-Post Markout PnL, Toxicity-Aware Optimal Quoting

## Why This Matters at Jane Street / Citadel / HRT

Most retail/academic market-making simulations assume fills arrive independently of future price moves. In real Limit Order Books, **informed toxic sweepers** cause sharp negative markouts ($\text{Fill} \to \text{Adverse Price Jump}$).

1. **Exact Ogata Thinning Bivariate Hawkes Flow:** Models mutually-exciting buy/sell sweep clustering with verified spectral radius $\rho < 1$ and analytical intensity match $\mathbb{E}[\boldsymbol{\lambda}] = (\mathbf{I} - \mathbf{\Gamma})^{-1}\boldsymbol{\mu}$.
2. **Real-Time VPIN + Hawkes Imbalance Defense:** Measures order-flow toxicity online over fixed volume buckets, widens spreads non-linearly above critical VPIN, and pulls the toxic-side quote under directional sweep pressure.
3. **200 ms Markout & Tail-Risk Audit:** Benchmarks Naive vs Static Avellaneda-Stoikov vs Hawkes-VPIN Quoter plus a 10,000-path PyTorch CUDA 99% VaR stress test.

## Run & Verify

```powershell
python day_by_day/day_01_hawkes_vpin_adversarial_mm/hawkes_vpin_adversarial_mm.py
python -m pytest -v tests/test_day01_hawkes_vpin.py
```
