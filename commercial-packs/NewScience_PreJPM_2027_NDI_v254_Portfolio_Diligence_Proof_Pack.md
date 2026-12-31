# NewScience Pre-JPM 2027 & Multi-Discipline Portfolio Due-Diligence Proof Pack (NDI v2.5.4)

**Publisher:** NewScience (`https://newscience.ac`) | Operated by O-mega Enterprise, Inc. (Delaware C-corp, United States) | Contact: `hello@newscience.ac`  
**Audience:** Biotech institutional investors, pharma BD & R&D scouting teams preparing for J.P. Morgan Healthcare Conference 2027 (Jan 11-14), and deep-tech venture & grant diligence desks across 8 scientific disciplines  
**Release Date:** December 31, 2026 | **Open Proof Identifiers:** Zenodo Kit `doi:10.5281/zenodo.25804151` | Portfolio Cookbook `doi:10.5281/zenodo.25818126` | OSF Pre-Registration `doi:10.17605/OSF.IO/9ER4V`

---

## 1. Two Immediate Diligence Problems Solved Before JPM 2027 (Jan 11-14)

1. **Pre-JPM Biotech Catalyst & Institutional Positioning Blind Spots:** Ahead of J.P. Morgan Healthcare Conference 2027, institutional desks and pharma BD teams need primary-source verification across confirmed conference talks, pending FDA PDUFA target dates, Phase 2/3 readout timing, cash runway, and specialist healthcare fund positioning without paying $25,000+ legacy terminal seats. NewScience links **144 confirmed JPM 2027 presentations**, **34 catalyst-heavy presenters**, **117 pending FDA PDUFA dates**, **297 expected 2027 clinical readouts**, **655 US-listed biotechs (4,602 dated events, 633 priced stock moves)**, and **82 specialist biotech hedge fund 13F portfolios (3,645 holdings)** in one source-linked registry.
2. **Translational Portfolio Literature Risk (Biotech, Materials, Energy, Physics, Neuroscience & AI-Science):** Multi-paper startup and R&D decks routinely hide two silent failure modes missed by citation counts and journal impact factors: (a) **Depth-1 retracted or Expression-of-Concern (EoC) foundation papers** underlying key claims, and (b) **recurring co-author-pair retraction history** across prior publications outside the submitted bibliography. Meanwhile, naive LLM diligence tools suffer **99.3% memorization leakage** (recognizing 136 of 137 de-identified famous papers from pretraining memory).

---

## 2. Verified NDI v2.5.4 Empirical Proof (Thin Method-Level Summary, Zero Private Weights)

| Evaluation Suite | Strictly Unseen Scope | Verified Result | Key Decision Lift |
|---|---|---|---|
| **Commercial Multi-Paper Portfolio Backtest (NDI v2.5.4, SHA-256 Sealed T0)** | `N = 30` real translational stacks (`107` papers across 5 disciplines: biotech, materials-chemistry, energy-physics, neuroscience-medai, ai-science; `0/107` training overlap) | **0.8533 AUROC** (`Brier 0.1672`) | **+0.0756** lift vs prior production portfolio mean (`0.7778`, `95% CI [+0.0134, +0.1722]`, **`p = 0.0043`**); **+0.2088** vs Journal 2yr IF (`0.6444`, **`p = 0.0203`**); **+0.0568** vs matched T0 citation velocity (`0.7956`); **0.0%** (`0/15`) breakthrough FP on homonym-safe Co-Author-Pair Retraction Watch History |
| **Single-Paper 8-Discipline Unseen OOS Benchmark (NDI v2.5.2+)** | `N = 261` strictly unseen papers across 8 disciplines (`0` training overlap) | **0.8599 AUROC** (`Brier 0.1699`) | **+0.0765** lift (`p < 0.0001`); Cohort A mature unretracted disputed vs landmarks **0.9054 AUROC** (`91.3%` breakthrough recall, `0.0%` breakthrough false direct-audit rate); Cohort D strictly preprint-masked Day-0 **0.8056 AUROC** (`p < 0.0001`) |
| **Live Anti-Phantom Depth-1 Retraction Watch Audit** | `578` multi-discipline papers (`23,074` Depth-1 edges) audited live against **65,887 Crossref Retraction Watch DOIs** (`doi:10.13003/c23rw1d9`) | **0.00% FP (`0/423`)** | Eliminates Crossref fuzzy-matcher phantom mis-links while keeping **100% (`12/12`)** true retracted/EoC foundation contagion catches live in production Postgres |
| **Live Production Reliability Audit (Dec 31, 2026)** | REST `/api/v1/evaluate-portfolio`, Streamable HTTP MCP `v1.1.0`, PyPI `newscience==0.3.0`, Stripe Checkout | **100% HTTP 200** | `5/5` live Stripe Checkout plans verified; `360` API-verified 5-layer discoveries (`2,819` primary sources, `2,063` quote-locked claims, `2,963` Depth 1-3 lineage edges) |

---

## 3. Ready-to-Use Commercial Offers & Self-Serve Verification (Live Today)

| Offer / Interface | Price & Access | Immediate Value for Buyers & Evaluators |
|---|---|---|
| **JPM 2027 Team Briefing Book** | **$149 once** (whole team, PDF + Excel updated daily through Jan 14) | 144 confirmed JPM 2027 talks cross-indexed with 34 catalyst-heavy presenters, FDA PDUFA dates, cash runway, and 82 specialist 13F biotech funds. Free Vertex sample PDF & Excel at `https://newscience.ac/jpm-healthcare-conference-2027/briefing-book?utm_source=commercial_pack&utm_medium=pdf&utm_campaign=prejpm_2027_ndi_v254` |
| **Researcher Pro** | **21-day free trial**, then **$49/mo** | Up to 25 papers per portfolio due-diligence batch (DOI/arXiv/BibTeX), IC-ready Markdown/CSV/JSON exports, full 3,645-row 13F holdings & 4,602-event biotech exports. `https://newscience.ac/pricing?utm_source=commercial_pack&utm_medium=pdf&utm_campaign=prejpm_2027_ndi_v254` |
| **Institutional (Up to 10 Seats + Model Rights)** | **$299/mo** or **$2,990/yr** (Stripe card/invoice or **AWS Marketplace**) | Full API, MCP, and internal modeling license across 8 scientific disciplines and biotech catalysts. AWS Marketplace: `https://aws.amazon.com/marketplace/pp/prodview-rtsgilmsydihm` |
| **Zero-Auth Live Testing (Web, Python, REST, MCP)** | **Free** (up to 5 papers/batch, zero sign-up) | Web Portfolio Audit: `https://newscience.ac/discoveries?utm_source=commercial_pack&utm_medium=pdf&utm_campaign=prejpm_2027_ndi_v254` | Python: `pip install -U newscience` (`v0.3.0`) | Official MCP: `ac.newscience/scientific-discovery-evaluator` (`v1.1.0`) |
| **External Scientist Blind Concordance Audit (10 min)** | **Open CC BY 4.0** (zero sign-up) | Domain PhD/MD scientists across all 8 disciplines can benchmark 2 blinded subfield cases at `https://newscience.ac/validation?utm_source=commercial_pack&utm_medium=pdf&utm_campaign=prejpm_2027_ndi_v254` (`doi:10.17605/OSF.IO/9ER4V`) |

---

## 4. Commercial IP Boundary & Governance

NewScience publishes aggregate out-of-sample benchmarks, open CC BY 4.0 blinded validation kits, and live reproducible API interfaces while retaining proprietary calibrated feature weights, scoring formulas, normalization constants, and private sealed backtest case lists as protected intellectual property of **O-mega Enterprise, Inc.** (Delaware file `5303497`). This document is research infrastructure documentation and is not investment or medical advice.
