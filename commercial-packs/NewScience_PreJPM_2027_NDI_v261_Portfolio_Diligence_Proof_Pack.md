# NewScience Pre-JPM 2027 & Multi-Discipline Portfolio Due-Diligence Proof Pack (NDI v2.6.1)

**Publisher:** NewScience (`https://newscience.ac`) | Operated by O-mega Enterprise, Inc. (Delaware C-corp, United States, file 5303497) | Contact: `hello@newscience.ac`  
**Audience:** Biotech institutional investors, pharma BD&L / search-and-evaluation teams preparing for J.P. Morgan Healthcare Conference 2027 (Jan 11-14), and deep-tech venture, grant, and metascience diligence desks across 8 scientific disciplines  
**Release Date:** December 31, 2026 | **Open Proof Identifiers:** Zenodo Blinded Kit `doi:10.5281/zenodo.25804151` | Portfolio Cookbook & SDK `doi:10.5281/zenodo.25818126` | OSF Pre-Registration `doi:10.17605/OSF.IO/9ER4V` | MetaArXiv Preprint `osf.io/preprints/metaarxiv/akrx3_v1`

---

## 1. Two Immediate Diligence Problems Solved Before JPM 2027 (Jan 11-14)

1. **Pre-JPM Biotech Catalyst & Institutional Positioning Blind Spots:** Ahead of J.P. Morgan Healthcare Conference 2027, institutional desks and pharma BD&L teams need primary-source verification across confirmed conference talks, pending FDA PDUFA target dates, Phase 2/3 readout timing, cash runway, and specialist healthcare fund positioning without $25,000+ legacy terminal seats. NewScience links **144 confirmed JPM 2027 presentations**, **34 catalyst-heavy presenters**, **117 pending FDA PDUFA dates**, **297 expected 2027 clinical readouts**, **655 US-listed biotechs (4,602 dated events, 633 priced stock moves)**, and **82 specialist biotech hedge fund 13F portfolios (3,645 holdings)** in one source-linked registry.
2. **Non-Retracted & Retracted Translational Portfolio Risk (Biotech, Materials, Energy, Physics, Neuroscience & AI-Science):** Startup and R&D decks routinely hide three failure modes missed by citation counts and journal impact factors: (a) **non-retracted translational fragility** (unvalidated clinical stacks, terminated linked trials, review-heavy hype without primary mechanistic support), (b) **Depth-1 retracted or Expression-of-Concern (EoC) foundation papers**, and (c) **anchor-author co-author-pair retraction history** across prior publications outside the submitted bibliography. Naive LLM diligence tools fail on historical papers due to **99.3% pretraining memorization leakage** (recognizing 136 of 137 de-identified landmark papers from memory).

---

## 2. Verified NDI v2.6.1 Empirical Proof (Thin Method-Level Summary, Zero Private Weights)

| Evaluation Suite | Strictly Unseen Scope | Verified Live Result | Key Decision Lift |
|---|---|---|---|
| **Non-Retracted Clinical Portfolio Backtest (NDI v2.6.1, Sealed T0, RW=0)** | `N = 48` strictly unseen non-retracted clinical portfolios (`24` FDA/EMA approvals vs `24` non-retracted Phase 2/3 failures across 5 therapeutic areas; `186` DOIs, `0/66,038` Retraction Watch hits even post-T0) | **0.7622 Full T0 AUROC** (`0.7309` zero-LLM deterministic, `0.7083` Day-0) | **+0.1128** vs NDI v2.5.4 (`p = 0.0157`); **+0.0903** vs Journal 2yr IF (`p = 0.0481`); **+0.2083** vs Day-0 citation velocity (`p = 0.0050`); **0/24 (0.0%)** approved breakthrough false negatives |
| **Multi-Discipline Portfolio Backtest (NDI v2.6.1, Headroom-Safe + Anchor-Author Guard)** | `N = 94` strictly unseen multi-discipline portfolios (`30`-stack commercial suite + `64`-stack expansion; combined **`N = 142`** unseen portfolios with `N = 48` clinical) | **0.8234 Full T0 AUROC** (`0.8533` on `N = 30` commercial suite, `p = 0.0043`; `0.8126` Day-0) | **+0.0521** lift vs v2.5.4 (`p = 0.0052`); **0/71 (0.0%)** breakthrough false positives across all `N = 142` unseen portfolios (Anchor-Author Guard cleanly rescues multi-center oncology trials like Opdivo/Keytruda while flagging true lab-history collapses at Grade F) |
| **Single-Paper 8-Discipline Unseen OOS Benchmark (Frozen Server Engine)** | `N = 261` strictly unseen papers across 8 disciplines (`0` training overlap) | **0.8599 AUROC** (`Brier 0.1699`) | **+0.0765** lift (`p < 0.0001`); Cohort A mature unretracted disputed vs landmarks **0.9054 AUROC**; Cohort D preprint-masked Day-0 **0.8056 AUROC** (`0.0000` single-paper regression under v2.6.1) |
| **Live Production Audit (Dec 31, 2026, `https://newscience.ac`)** | Live REST `/api/v1/evaluate-portfolio`, ClinicalTrials.gov v2 + NIH RePORTER v2 corroboration, 65,887-DOI Retraction Watch GIN index, MCP `v1.1.0`, PyPI `newscience==0.3.0` | **100% HTTP 200 · 0 IP Leaks** | Live `BV03` Opdivo Grade A (`92.30`, `AnchorRW = 0`, `12` CT.gov trials, `20` NIH grants); Keytruda Grade A (`83.83`); Retracted Collapse Control Grade F (`2.00`, fraud-gated); `11/11` arXiv D1 coverage; `360` 5-layer indexed discoveries (`2,819` primary sources) |

---

## 3. Ready-to-Use Commercial Offers & Zero-Auth Live Verification

| Offer / Interface | Price & Access | Immediate Value for Buyers & Independent Evaluators |
|---|---|---|
| **JPM 2027 Team Briefing Book** | **$149 once** (whole team, PDF + Excel updated daily through Jan 14) | 144 confirmed JPM 2027 talks cross-indexed with 34 catalyst-heavy presenters, FDA PDUFA dates, cash runway, and 82 specialist 13F biotech funds. Free Vertex sample PDF & Excel at `https://newscience.ac/jpm-healthcare-conference-2027/briefing-book?utm_source=commercial_pack&utm_medium=pdf&utm_campaign=prejpm_2027_ndi_v261` |
| **Researcher Pro** | **21-day free trial**, then **$49/mo** | Up to 25 papers per NDI v2.6.1 portfolio audit (DOI/arXiv/BibTeX), live ClinicalTrials.gov v2 + NIH RePORTER v2 corroboration, IC-ready Markdown/CSV/JSON exports, full 3,645-row 13F & 4,602-event biotech exports. `https://newscience.ac/pricing?utm_source=commercial_pack&utm_medium=pdf&utm_campaign=prejpm_2027_ndi_v261` |
| **Institutional Feed (Up to 10 Seats + Model Rights)** | **$299/mo** or **$2,990/yr** (Stripe or **AWS Marketplace**) | Full API, MCP, webhooks, and internal modeling license across 8 disciplines and biotech catalysts. AWS Marketplace: `https://aws.amazon.com/marketplace/pp/prodview-rtsgilmsydihm` |
| **Zero-Auth Live Testing (Web, Python, REST, MCP)** | **Free** (up to 5 papers/batch, zero sign-up) | Live Web Auditor: `https://newscience.ac/discoveries?mode=portfolio&utm_source=commercial_pack&utm_medium=pdf&utm_campaign=prejpm_2027_ndi_v261` \| Python: `pip install -U newscience` (`v0.3.0`) \| Official MCP: `ac.newscience/scientific-discovery-evaluator` (`v1.1.0`) |
| **External Scientist Blind Concordance Audit (10 min)** | **Open CC BY 4.0** (zero sign-up) | Independent domain PhD/MD scientists and metascience researchers across 8 disciplines can benchmark 2 blinded cases at `https://newscience.ac/validation?utm_source=commercial_pack&utm_medium=pdf&utm_campaign=prejpm_2027_ndi_v261` (`doi:10.17605/OSF.IO/9ER4V`) |

---

## 4. Commercial IP Boundary & Governance

NewScience publishes aggregate out-of-sample benchmarks, open CC BY 4.0 blinded validation kits, and live reproducible API interfaces while retaining proprietary calibrated feature weights, scoring coefficients, normalization constants, and private sealed backtest case lists as protected intellectual property of **O-mega Enterprise, Inc.** (Delaware file `5303497`). This document is research infrastructure documentation and is not investment or medical advice.
