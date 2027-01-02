# NewScience Pre-Registered Blinded Concordance Evaluation Kit (`NDI-BC-2026-01`)

[![PROSP-CAT-27 Zenodo DOI](https://img.shields.io/badge/PROSP--CAT--27%20DOI-10.5281%2Fzenodo.25888904-blue)](https://doi.org/10.5281/zenodo.25888904)
- **PH23-CAT-27 Phase 2/3 Clinical Readout Replication (N = 380; 198 sponsor-disjoint blind TEST):** [PH23_CAT27_PROOF.md](PH23_CAT27_PROOF.md) (`+0.0581` blind TEST AUROC lift, `p = 0.049`; `81.8%` blind TEST failure PPV on strict prior drug termination; empirical PDUFA vs Phase 2/3 readout split applied to live JPM 2027 Catalyst risk tiers).

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25866561.svg)](https://doi.org/10.5281/zenodo.25866561)


## 2 January 2027 Update: 1-Minute Online Blind Audit & Sealed Prospective 2027 Benchmark (`PROSP-CAT-27`)

- **Take the 1-minute single-question blind audit online (no account required):** [https://newscience.ac/validation](https://newscience.ac/validation) (compare one blinded Arm A vs Arm B pair in 60 seconds; full 16-case multi-discipline protocol also available).
- **Cryptographically Sealed Prospective 2027 Biotech Catalyst Benchmark (`PROSP-CAT-27`, T0 = 2027-01-02 UTC):** [PROSP_CAT27_COMMITMENT_2027_01_02.md](PROSP_CAT27_COMMITMENT_2027_01_02.md) locks **N = 120** strictly future 2027 FDA PDUFAs and Phase 2/3 readouts (`cohort SHA-256: 38043d7b17a78ba6869b6ebf93a77df186cdc9350fb4180d6e41af89b937101e`, `predictions SHA-256: 4c605186b99db5a7f4855a5d43231884e39e10fc9417f3c7a4da139b944c8ae4`) with frozen 2 Jan 2027 offline, live-web, and tiered frontier AI baselines for zero-memorization adjudication at Q1 2027, H1 2027, and FY 2027 checkpoints.
- **SEC-CAT-27, CAT-27, and PRED-CAT-27 thin method proof:** [SEC_CAT27_AND_CAT27_PROOF.md](SEC_CAT27_AND_CAT27_PROOF.md).

This repository packet contains the public, zero-leak evaluation materials for **Protocol NDI-BC-2026-01**: an independent blinded concordance study testing whether structured multi-layer prior-work lineage and citing-literature audit dossiers improve scientific diligence over standard bibliographic search across 8 scientific disciplines.

**Version 1.1.1 (1 January 2027).** Version 1.1.1 replaces the figures for our own scores in Section 1 of the protocol, which were too high, and changes nothing else. Version 1.1.0 was amended before any rating was received: the briefings no longer state our own verdict, and eight dossiers cite outside sources instead of the paper itself. Section 7 of the protocol lists every change.

## How well our own scores do (corrected 1 January 2027)

Until 1 January 2027 this page gave figures for our own scores between AUROC `0.7406` and `0.9881`. Most did not hold up, and **please do not use them**. What replaces them:

- **One paper's claim:** AUROC 0.86 on 261 papers, none of them among the 219 the score was calibrated on. It reads what other scientists have since published about a claim. **It does not predict:** on 420 biomedical papers retracted in November and December 2026, scored only on what was public on 31 October 2026, it reached 0.54. Publication counts reached 0.64 and one plain question to an AI model about the abstract reached 0.80.
- **A set of papers:** AUROC 0.74 on 206 sets, no better at predicting than simple counts.
- **Older files:** the proof packs and dossiers in [`commercial-packs/`](./commercial-packs/) and [`dossiers/`](./dossiers/) are withdrawn. Each address now opens the corrected results.
- **All corrected results, with every figure they replace:** https://doi.org/10.5281/zenodo.25819332. Always current: https://newscience.ac/validation

The blinded study below asks people, not our scores, so its cases, questions and sealed answer key are unchanged.

## Files Included

1. **`PROTOCOL_NDI_BC_2026_01.md`**
   Pre-registered protocol detailing the scientific rationale, thin method-level proof summary, randomized 2-arm crossover blinding procedure, primary and secondary endpoints, statistical analysis plan, kill criteria, and commercial IP zero-leak disclosure boundary.
2. **`BLINDED_DOSSIERS_16_CASES.json`**
   Machine-readable JSON packet of 16 primary-API-verified cases (`CASE-01` through `CASE-16`, 2 cases per discipline across all 8 NewScience disciplines). Each case presents brand-stripped Briefing Arm A vs Briefing Arm B with zero proprietary weights, zero calibrated scores, and zero leaked ground-truth labels.
3. **`BLINDED_DOSSIERS_16_CASES.md`**
   Human-readable Markdown version of the exact same 16 blinded case dossiers for rapid offline review.
4. **`SCORING_SHEET_TEMPLATE.csv`**
   Structured reviewer response template for Quick Domain Audits (2 cases in your field, ~10 min) or Full Cross-Discipline Audits (8 or 16 cases, ~25 to 40 min).

## Cryptographic Blinding Commitment

The sealed blinding key and ground-truth stratum labels are held privately prior to external unblinding. Their cryptographic digest is:

`SHA-256: 01db7af88fe455a8893b9eb2ad059dea9872e4c6004b9330d90dfef3d3dae997`

## How to Participate

- **Permanent Zenodo Archive:** `https://doi.org/10.5281/zenodo.25804150` always opens the newest version. Version 1.1.0 stays at `https://doi.org/10.5281/zenodo.25855026` and version 1.0.0 at `https://doi.org/10.5281/zenodo.25804151`
- **OSF Public Pre-Registration:** `https://doi.org/10.17605/OSF.IO/9ER4V` (`https://osf.io/9er4v/`)
- **GitHub Companion Mirror:** `https://github.com/founden-bot/ndi-blinded-validation-kit`
- **Interactive Browser Workbench:** `https://newscience.ac/validation`
- **Methodology Overview:** `https://newscience.ac/methodology`
- **Python SDK & CLI:** `pip install newscience` (`https://pypi.org/project/newscience/`)
- **Direct Research Inquiries / R&D Pilots:** `hello@newscience.ac`

License: **CC BY 4.0** (evaluation protocol and public bibliographic provenance packet).

## Live interfaces (no account needed)

- **MCP Registry:** `ac.newscience/scientific-discovery-evaluator` at `https://newscience.ac/api/mcp/scientific-discovery` and `ac.newscience/clinical-evidence` at `https://newscience.ac/api/mcp`
- **Python:** `pip install -U newscience` (`v0.3.1`), with `newscience evaluate <DOI_OR_ARXIV>` and `newscience portfolio --bibtex sample_portfolio.bib`
- **REST API (OpenAPI 3.1):** `POST https://newscience.ac/api/v1/evaluate-paper`, `POST https://newscience.ac/api/v1/evaluate-portfolio`, `GET https://newscience.ac/api/v1/discoveries`
- **Sample list of papers to try:** [`portfolio-diligence/PORTFOLIO_DILIGENCE_SAMPLE_PACK.md`](./portfolio-diligence/PORTFOLIO_DILIGENCE_SAMPLE_PACK.md) and [`sample_portfolio.bib`](./portfolio-diligence/sample_portfolio.bib)
