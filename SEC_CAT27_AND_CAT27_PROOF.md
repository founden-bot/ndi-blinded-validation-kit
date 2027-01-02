# Primary-Source Biotech Catalyst Diligence & Predictive Validity Proof: SEC-CAT-27, Live Web-AI Baseline & PRED-CAT-27 (1-2 January 2027)

Three pre-registered, zero-overlap primary-source benchmarks tested NewScience's clinical and SEC catalyst diligence engine against both **offline** and **live web-enabled** frontier AI baselines, plus strictly zero-lookahead historical outcomes across 2023-2026.

## 1. SEC-CAT-27 (2 Jan 2027): Four-Arm Discrepancy Detection Including Live Web-Enabled Frontier AI (`N = 70` Unseen 2027 Catalysts)

- **Cohort:** `N = 70` strictly unseen public-biotech 2027 catalysts (`22` unseen JPM 2027 presenters + `48` non-JPM across `69` US tickers; `0/70` overlap with prior catalog or `CAT-27`), backed by verbatim 2025-2026 SEC EDGAR `10-Q`/`10-K`/`20-F`/`S-1`/`8-K` excerpts.
- **External Mechanical Ground Truth (Zero LLM):** `44` positives carrying `71` verified undisclosed discrepancies across live CT.gov v2 + archived 2022/2025 snapshots, live EU-CTIS statutory full protocols (`23/70` exact NCT matches; `6` undisclosed exclusions/corrective measures), FDA CRL archives, official EMA EPAR JSON, and Europe PMC errata vs `26` clean controls.

| Arm (Exact same frontier model `gemini-4-neon-low`) | Recall at `<= 5%` FPR | Clean-Control FPR | Raw Recall / FPR | AUROC | Lift vs Live `WEB_FILING` (McNemar) | Blind-Judge Instance Catch (`71` GT) | Unsupported Claims |
|---|---:|---:|---:|---:|---:|---:|---:|
| `PLAIN_FILING` (offline, SEC excerpt alone) | `5/44 (11.4%)` | `0/26 (0.0%)` | `11.4% / 0.0%` | `0.5205` | `-11.4 pp` | `3/71 (4.2%)` | `3/6 (50.0%)` |
| `WEB_FILING` (**live web search enabled**, `70/70` searched) | `10/44 (22.7%)` | `1/26 (3.8%)` | `54.5% / 19.2%` | `0.6879` | Baseline (live web) | `17/71 (23.9%)` | `19/36 (52.8%)` |
| `NS_RAW_SYNTHESIS` (non-circular raw records + interim guardrail, zero diff flags) | `38/44 (86.4%)` | `0/26 (0.0%)` | `86.4% / 0.0%` | `0.9729` | **`+63.6 pp`** (`p = 7.45e-9`) | Raw-record synthesis | `0/26` clean false alarms |
| `NS_SEC_DIFF` (production guardrailed diff + grounded synthesizer) | `44/44 (100.0%)` | `0/26 (0.0%)` | `100.0% / 0.0%` | `1.0000` | **`+77.3 pp`** (`p = 1.16e-10`) | **`71/71 (100.0%)`** (`kappa = 1.000`) | **`0/71 (0.0%)`** |

- **Why live web-enabled frontier AI still misses 76% of exact discrepancies:** Live web search easily finds public FDA CRLs (`4/4`) and EMA splits (`1/1`), but catches **`0/21 (0.0%)`** historical CT.gov timeline slips, **`1/16 (6.2%)`** historical enrollment shifts, **`0/6 (0.0%)`** EU-CTIS statutory exclusions/corrective measures, and only **`3/12 (25.0%)`** Europe PMC errata, while introducing `19.2%` clean-control false alarms and `52.8%` unsupported claims.
- **Fragility audit:** Confirmed on 1:1 exact matched controls (`N = 52`: `+84.6 pp` diff / `+69.2 pp` raw), Leave-One-Class-Out across all 9 classes (min `+86.5 pp` / `+72.5 pp`), and Leave-One-Ticker-Out (`69` tickers).

## 2. PRED-CAT-27 (2 Jan 2027): Zero-Lookahead Historical Predictive Validity (`N = 192` Concluded 2023-2026 Catalysts)

Across `122` exact-year and application-type matched FDA PDUFAs (`61` CRLs vs `61` approvals, 2023-2026) and `70` concluded 2026 Phase 2/3 trials (`35` failures/stops vs `35` FDA-approved pivotal trials), enforcing strict pre-event timestamps (`lastUpdatePostDate < decision date`):
- **What predicts subsequent failure/CRL:**
  1. **Strictly pre-decision finalized terminated Phase 2/3 trial on the same drug (`F_CT_PRIOR_TERM_STRICT`):** **`14/61` CRLs vs `2/61` approvals (`87.5%` PPV, `OR = 8.79`, `95% CI [1.90, 40.60]`, exact Fisher `p = 0.00222`)**; unique-drug dedup `13/55` vs `2/61` (`p = 0.00154`); consistent in all 4 years (`2023: 5/18 vs 0/18`, `2024: 2/11 vs 1/11`, `2025: 4/17 vs 0/17`, `2026: 3/15 vs 1/15`) and inside experienced sponsors (`7/22 vs 0/20`, `p = 0.0092`).
  2. **Pre-event FDAAA `> 12m` overdue unposted results (`F_CT_UNPOSTED_PRE`):** **`24/96` failures/CRLs vs `12/96` approvals pooled across `N = 192` (`66.7%` PPV, `OR = 2.33`, `95% CI [1.09, 5.00]`, `p = 0.0410`)**.
  3. **Zero-parameter fixed-sign clinical-execution score (`Prior Term + FDAAA Unposted + Sponsor Inexperience`) on `PRED-PDUFA-27`:** **`AUROC = 0.6547`** vs `0.5015` sponsor-experience baseline (**`+0.1532`**, `95% CI [+0.0718, +0.2453]`, `p = 0.0007`).
- **What is disclosure/timing diligence ONLY (does NOT predict failure):** Aggregate "any flag" (`OR = 1.39, p = 0.47`), routine `>= 6m` CT.gov timeline slips (`OR = 1.00, p = 1.00`), prior CRL resubmissions (`OR = 0.59, p = 0.56`), and 3-month PDUFA extensions (`OR = 0.72, p = 0.64`). Pre-2026 enrollment cuts `<= -20%` were suggestive (`6/35 vs 0/35`, `p = 0.025`; `3/35 vs 0/35`, `p = 0.24` restricted strictly to ongoing trials) and remain underpowered.
- **Methodological note on retrospective AI baselines:** Frontier AI models tested retrospectively on concluded 2025-2026 PDUFAs show severe pretraining memorization (`0.89` in 2025 vs `0.63` in H2 2026) and web-search temporal leakage (`0.98`), so AI-vs-AI predictive comparisons require prospective 2027 tracking.

## 3. Live Surfaces
- **Full Benchmark & Limits:** https://newscience.ac/validation#results
- **JPM 2027 Team Briefing Book (`$149` one-time, PDF + Excel, 50 audited products across 41 presenters):** https://newscience.ac/jpm-healthcare-conference-2027/briefing-book
- **Live MCP Server (`100/100 A+`, 19 compact tools):** https://newscience.ac/api/mcp
