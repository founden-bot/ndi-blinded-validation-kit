# NewScience Pre-Registered Blinded Concordance Evaluation Kit (`NDI-BC-2026-01`)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25855026.svg)](https://doi.org/10.5281/zenodo.25855026)

**Version 1.1.0 (1 January 2027).** Amended before any rating was received: the briefings no longer state our own verdict, and eight dossiers cite outside sources instead of the paper itself. Section 7 of the protocol lists every change.

This repository contains the public, zero-leak evaluation materials for **Protocol NDI-BC-2026-01**: an independent blinded concordance study testing whether structured multi-layer prior-work lineage and citing-literature audit dossiers improve scientific diligence over standard bibliographic search across 8 AI-accelerated scientific disciplines.

## Thin Method-Level Proof (NDI v2.2, N = 219 Multi-Discipline Benchmark)

Across a 219-paper, 8-discipline benchmark evaluated under strict 5-fold cross-validation and leave-one-discipline-out (LODO) testing, decomposing full-text citing contexts into direct dedicated audits, collective multi-paper systematic audits, and independent operational validations achieved:

- **All-219 out-of-fold AUROC:** `0.9881` (Pre-Retraction `0.9827`, Brier calibration error `0.0392`, top-10% and top-25% precision `100.0%`)
- **8-Discipline LODO AUROC (unseen discipline):** `0.9789` (Math/Neuroscience/Physics `1.0000`, Materials `0.9907`, Biology `0.9850`, Climate `0.9744`, CS `0.9103`, Astrophysics `0.8958`)
- **Citation-Matched 1:1 AUROC (N = 90):** `0.9689` (`+0.3422` AUROC over citation velocity, `p < 0.0001`)
- **Disputed-AI (`N1`) false-positive rate @ 0.50:** `15.0%` (`3/20`, down from `35.0%` before full-text citing-stance decomposition)

*Commercial IP Boundary:* This repository exposes only the public CC BY 4.0 evaluation protocol, blinded dossiers, and method-level summary metrics. Proprietary calibrated feature weights, scoring coefficients, and sealed answer keys remain strictly private (`O-mega Enterprise, Inc.`).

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

## Permanent Archive & Participation

- **Permanent Zenodo DOI:** https://doi.org/10.5281/zenodo.25855026 (version 1.1.0); https://doi.org/10.5281/zenodo.25804151 (version 1.0.0, submitted to Zenodo Metascience, Research Integrity Resources, Science Governance & Scientometrics, and Scientometrics communities)
- **OSF Public Open-Ended Pre-Registration DOI:** https://doi.org/10.17605/OSF.IO/9ER4V (https://osf.io/9er4v/)
- **MetaArXiv Preprint (submitted 2026-12-30, pending pre-moderation):** https://osf.io/preprints/metaarxiv/akrx3_v1
- **Universal Live Citing-Literature Audit (`https://newscience.ac/discoveries`):** `0.8926` unseen AUROC across 250M+ DOIs and arXiv IDs (zero LLM memorization leakage).
- **Interactive Browser Workbench:** https://newscience.ac/validation
- **Methodology Overview:** https://newscience.ac/methodology
- **Python SDK & CLI:** `pip install newscience` (https://pypi.org/project/newscience/)
- **Direct Research Inquiries / Institutional R&D Pilots:** hello@newscience.ac

License: **CC BY 4.0** (evaluation protocol and public bibliographic provenance packet).
## Live Developer Interfaces (Zero-Leak Public Access)

- **Official MCP Registry (Streamable HTTP, No Auth Required):**
  - `ac.newscience/scientific-discovery-evaluator` (`v1.0.0`): `https://newscience.ac/api/mcp/scientific-discovery` (`evaluate_paper`, `search_discoveries`, `get_discovery_lineage`)
  - `ac.newscience/clinical-evidence` (`v1.15.0`): `https://newscience.ac/api/mcp`
- **Python Client (PyPI):** `pip install newscience` (`v0.2.0`, `https://pypi.org/project/newscience/`) with `evaluate_paper()`, `discoveries()`, `discovery()`, and CLI `newscience evaluate <DOI_OR_ARXIV>`
- **REST API (OpenAPI 3.1):** `POST https://newscience.ac/api/v1/evaluate-paper`, `GET https://newscience.ac/api/v1/discoveries`
- **NDI v2.5 Method-Level Validation Summary (Thin Proof, Zero Private Weights Exposed):**
  - Strictly zero-LLM-memory Day-0 paper evaluation + decomposed full-text citing-stance audit across 8 scientific disciplines
  - Blind 2025-2026 unseen Day-0 AUROC: **0.8381** (`+0.0406` lift, `p = 0.022`); Early T+1yr 8-discipline LODO AUROC: **0.9478**; Mature 8-discipline LODO AUROC: **0.9791**
  - Empirically motivated by our N=219 blind de-identification audit showing frontier LLMs recognize **99.3% (136/137)** of scrubbed landmark papers from pretraining memory

## NDI v2.5.2 Commercial R&D Proof Dossiers (Dec 31, 2026)

On December 31, 2026, NewScience verified **NDI v2.5.2** on strictly unseen 8-discipline out-of-sample benchmarks (`N = 261`, zero training overlap): **0.8599 combined OOS AUROC** (`+0.0765`, `p < 0.0001`, Brier `0.2403 -> 0.1699`), **0.9054 AUROC** on mature unretracted disputed claims vs citation-matched landmarks (Cohort A, `N = 57`, `91.3%` breakthrough recall, `0.0%` breakthrough false direct-audit rate, independent of Semantic Scholar rate limits via OpenCitations Index v2 + Meta v1), and **0.8056 AUROC** on strictly preprint-masked Day-0 claims (Cohort D, `N = 80`, `+0.2673` lift, `p < 0.0001`), backed by **360 API-verified 5-layer discoveries** across all 8 disciplines.

Three thin, zero-leak vertical proof dossiers (house-styled PDF + Markdown, `verify_zero_leak.py` PASS) are published in [`dossiers/`](./dossiers/):
- **Biology, Pharma & Clinical R&D:** [Markdown](./dossiers/NewScience_NDI_v252_Biology_Pharma_RD_Dossier.md) | [PDF](./dossiers/NewScience_NDI_v252_Biology_Pharma_RD_Dossier.pdf)
- **Materials, Chemistry & Energy R&D:** [Markdown](./dossiers/NewScience_NDI_v252_Materials_Chemistry_Energy_RD_Dossier.md) | [PDF](./dossiers/NewScience_NDI_v252_Materials_Chemistry_Energy_RD_Dossier.pdf)
- **Frontier Deep-Tech VC & Grant Diligence:** [Markdown](./dossiers/NewScience_NDI_v252_Frontier_DeepTech_VC_Diligence_Dossier.md) | [PDF](./dossiers/NewScience_NDI_v252_Frontier_DeepTech_VC_Diligence_Dossier.pdf)

## NDI v2.5.3 Portfolio Due-Diligence & Anti-Phantom Retraction Watch Pack

Audit multi-paper bibliographies (DOIs, arXiv IDs, or BibTeX) against **65,887 Crossref Retraction Watch DOIs** (`doi:10.13003/c23rw1d9`) with NDI v2.5.3's Anti-Phantom Guard (`0/423` breakthrough false positives, `12/12` true retracted/EoC foundation catches):
- **Reproducible Sample Pack & Commands:** [`portfolio-diligence/PORTFOLIO_DILIGENCE_SAMPLE_PACK.md`](./portfolio-diligence/PORTFOLIO_DILIGENCE_SAMPLE_PACK.md) | [`sample_portfolio.bib`](./portfolio-diligence/sample_portfolio.bib)
- **Live Interfaces:** Web UI (`https://newscience.ac/discoveries` -> Portfolio audit tab), REST `POST https://newscience.ac/api/v1/evaluate-portfolio`, Python `pip install -U newscience` (`v0.3.0`, `newscience portfolio --bibtex sample_portfolio.bib`), Official MCP `ac.newscience/scientific-discovery-evaluator` (`evaluate_portfolio`).

## Pre-JPM 2027 & NDI v2.5.4 Commercial Portfolio Due-Diligence Proof Pack (Dec 31, 2026)

- **Zenodo Permanent DataCite DOI:** [`10.5281/zenodo.25823058`](https://doi.org/10.5281/zenodo.25823058) (CC BY 4.0, zero proprietary weights or sealed catches disclosed)
- **Files in this repo:** [Proof Pack Markdown](./commercial-packs/NewScience_PreJPM_2027_NDI_v254_Portfolio_Diligence_Proof_Pack.md) | [2-Page House-Styled PDF](./commercial-packs/NewScience_PreJPM_2027_NDI_v254_Portfolio_Diligence_Proof_Pack.pdf)
- **Headline Strictly Unseen Proof (NDI v2.5.4):** `0.8533` commercial portfolio T0 AUROC across `N = 30` real translational stacks (`107` papers, 5 disciplines, `p = 0.0043` vs prior portfolio mean `0.7778`, `p = 0.0203` vs Journal IF `0.6444`, `0.0%` breakthrough FP on homonym-safe Co-Author-Pair Retraction Watch History), `65,887` Crossref Retraction Watch DOIs live, `100% HTTP 200` across REST/MCP `v1.1.0`/PyPI `0.3.0`, and `5/5` live Stripe Checkout plans ahead of JPM Healthcare Conference 2027 (`Jan 11-14`).


## Pre-JPM 2027 Clinical & 4-Domain Physical-Artifact Proof Pack (Dec 31, 2026)

- **Proof Pack (2-page PDF + Markdown):** [PDF](dossiers/NewScience_PreJPM_2027_Clinical_and_Physical_Artifact_Proof_Pack.pdf) | [Markdown](dossiers/NewScience_PreJPM_2027_Clinical_and_Physical_Artifact_Proof_Pack.md)
- **Live Non-Retracted Clinical Portfolios (NDI v2.6.1, live on newscience.ac):** `0.7622` Full T0 AUROC on `N=48` unseen clinical portfolios (`p=0.0157`; `0/24` approved breakthrough FN; `0/66,038` Retraction Watch hits).
- **Newly Validated 4-Domain Physical-Artifact Audit (NDI v2.7 offline validation, entering server-only rollout):** `0.7529` Full T0 AUROC (`+0.1465` vs v2.6.1, `p<0.0001`; `0.7754` 4-domain LODO CV; `0.8237` physical-artifacts-only LODO CV) on `N=64` non-clinical portfolios (Structural Biology `0.984`, Open Genomics `0.922`, Materials `0.703`, Computational/Math/Earth `0.641`); `0.7406` pooled across `N=206` unseen portfolios (`0/103` breakthrough anchor-RW FP).
- **Run a Live Audit or 10-Minute Blind Concordance Check (Zero Sign-Up):** [Portfolio Auditor](https://newscience.ac/discoveries?mode=portfolio&utm_source=github&utm_medium=readme&utm_campaign=ndi_validation_kit) | [10-Min OSF Blind Audit (`NDI-BC-2026-01`)](https://newscience.ac/validation?utm_source=github&utm_medium=readme&utm_campaign=ndi_validation_kit) | [21-Day Free Researcher Pro Trial](https://newscience.ac/pricing?utm_source=github&utm_medium=readme&utm_campaign=ndi_validation_kit)
