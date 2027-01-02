# Primary-Source Biotech Catalyst Diligence Proof: SEC-CAT-27 & CAT-27 (1-2 January 2027)

Two pre-registered, zero-overlap head-to-head benchmarks across **140 strictly unseen 2027 biotech catalysts** (`70` in `CAT-27` + `70` in `SEC-CAT-27`, `0` overlap with each other or with NewScience's JPM 2027 catalog) tested whether primary-source multi-registry diffing catches undisclosed clinical, regulatory, and statutory protocol discrepancies missed by the exact same frontier AI model reading sponsor press releases or SEC EDGAR investor filings alone.

## 1. SEC-CAT-27 (2 Jan 2027): SEC EDGAR Filings + EU-CTIS Statutory Protocols + Multi-Registry Diffing

- **Cohort:** `N = 70` strictly unseen public-biotech 2027 catalysts (`22` unseen JPM 2027 medicines presenters + `48` non-JPM biotechs across `69` US tickers), each carrying verbatim 2025-2026 SEC EDGAR `10-Q`/`10-K`/`20-F`/`S-1`/`8-K` investor filing excerpts.
- **External Mechanical Ground Truth (Zero LLM):** `44` positives carrying `71` verified undisclosed discrepancies across live ClinicalTrials.gov v2 + archived 2022/2025 snapshots, live EU-CTIS statutory full protocols (`23/70` exact NCT matches; `6` undisclosed statutory exclusions or regulatory corrective measures), FDA CRL archives, official EMA EPAR JSON, and Europe PMC errata vs `26` clean controls.
- **Interim-Readout Alignment Guardrails:** Explicitly distinguishes labeled interim/preliminary/initial readouts from full trial primary completion dates, cutting clean-control false alarms from `9.4%` (`3/32` in `CAT-27`) to **`0.0%` (`0/26`)**.

| Arm (Exact same frontier model, `0` tool calls) | Case Recall at `<=5%` FPR | Clean-Control FPR | AUROC | Exact McNemar `p` vs `PLAIN_FILING` | Blind-Judge Instance Catch (`71` GT) | Unsupported Claims |
|---|---:|---:|---:|---:|---:|---:|
| `PLAIN_FILING` (SEC EDGAR excerpt + quote alone) | `5/44 (11.4%)` | `0/26 (0.0%)` | `0.5205` | Baseline | `3/71 (4.2%)` | `3/6 (50.0%)` |
| `NS_RAW_SYNTHESIS` (Non-circular ablation: raw unfiltered registry records + interim guardrail, zero diff flags) | `38/44 (86.4%)` | `0/26 (0.0%)` | `0.9729` | `2.33e-10` (`+75.0 pp`) | Independent raw-record synthesis | `0/26` clean-control false alarms |
| `NS_SEC_DIFF` (Production guardrailed diff + grounded synthesizer) | `44/44 (100.0%)` | `0/26 (0.0%)` | `1.0000` | `3.64e-12` (`+88.6 pp`) | `71/71 (100.0%)` (`kappa = 1.000`) | `0/71 (0.0%)` |

**Where plain frontier AI reading SEC filings missed (`PLAIN_FILING` vs `NS_SEC_DIFF`):** CT.gov timeline slips `>=6m` (`0/21` vs `21/21`), enrollment shifts `>=20%` (`0/16` vs `16/16`), FDAAA `>12m` unposted results (`0/9` vs `9/9`), posted primary efficacy misses (`0/2` vs `2/2`), Europe PMC errata (`0/12` vs `12/12`), EU-CTIS statutory exclusions omitted from CT.gov (`0/5` vs `5/5`), and EU-CTIS corrective measures (`0/1` vs `1/1`).

## 2. CAT-27 (1 Jan 2027): Sponsor Press Releases & Abstracts vs Multi-Registry Diffing

- **Cohort:** `N = 70` separate strictly unseen 2027 catalysts (`39` unseen JPM 2027 presenter catalysts + `31` non-JPM; `38` positives carrying `63` verified undisclosed discrepancies vs `32` clean controls).
- **Results:** `NS_DIFF` reached `38/38 (100.0%)` recall at `3/32 (9.4%)` FPR (AUROC `0.9663`) vs `PLAIN_PR` `10/38 (26.3%)` at `2/32 (6.2%)` FPR (AUROC `0.5744`, Delta `+73.7 pp`, exact McNemar `p = 7.45e-9`), `62/63 (98.4%)` vs `9/63 (14.3%)` exact facts (blind judge `kappa = 0.8487`), and `7.7%` vs `47.1%` unsupported claims.

## 3. Scope Limits & Live Surfaces

- **Scope boundary:** Both benchmarks measure detection of undisclosed historical, registry, regulatory, and EU-CTIS statutory protocol discrepancies. Neither claims to predict future clinical trial success or FDA approval outcomes.
- **1-Minute Blinded Evidence Audit (no account required):** https://newscience.ac/validation
- **JPM 2027 Team Briefing Book (`$149` one-time, PDF + Excel, 50 audited products across 41 presenters):** https://newscience.ac/jpm-healthcare-conference-2027/briefing-book
- **Live MCP Server (`100/100 A+`, 19 core tools):** https://newscience.ac/api/mcp
