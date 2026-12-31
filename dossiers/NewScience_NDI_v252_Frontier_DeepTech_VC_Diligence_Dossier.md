# NDI v2.5.2 Technical Diligence Proof Dossier: Frontier Deep-Tech Venture & Grant Evaluation

**Publisher:** NewScience (`https://newscience.ac`) | Operated by O-mega Enterprise, Inc. (United States) | Contact: `hello@newscience.ac`  
**Intended Audience:** Frontier deep-tech VC investment committees, technical diligence partners, and science-focused R&D funders  
**Release & Open Validation Links:** NDI v2.5.2 (Dec 31, 2026) | Pre-Registered Protocol `NDI-BC-2026-01` (`doi:10.17605/OSF.IO/9ER4V`) | Zenodo Kit (`doi:10.5281/zenodo.25804151`) | MetaArXiv Preprint (`https://osf.io/preprints/metaarxiv/akrx3_v1`)

## 1. The Diligence Failure Mode
Deep-tech investors and science funders routinely make multi-million-dollar commitments backed by one or two flagship preprints or high-profile journal papers. Three blind spots create costly diligence misses: (1) high-prestige unretracted claims in top venues accumulate massive citation volume before critical audits surface (for example, chip-placement RL in Markov, Commun. ACM 2024, or materials synthesis claims in Cheetham & Seshadri, Chem. Mater. 2024); (2) naive LLM diligence tools suffer 99.3% memorization leakage (136 of 137 de-identified famous papers recognized from pretraining memory), confusing publicity with technical novelty; and (3) withdrawn or unrefereed hype preprints remain unflagged in standard citation databases.

## 2. Verified NDI v2.5.2 Empirical Proof (Zero Private Weights Exposed)
NewScience NDI v2.5.2 delivers reproducible, API-first scientific due diligence across 8 disciplines without LLM memorization bias and without exposing proprietary server-side scoring IP. Across N = 261 strictly unseen out-of-sample papers, NDI v2.5.2 achieved 0.8599 AUROC (+0.0765 lift, 95% CI [+0.0478, +0.1088], p < 0.0001), 0.9054 AUROC on mature unretracted disputed claims (Cohort A), and 0.8056 AUROC on strictly preprint-masked Day-0 papers (Cohort D, zero citations, zero journal IF, unindexed references).

| Benchmark Cohort | Scope | Headline Result | Key Verification Signal |
|---|---|---|---|
| **Combined Strictly Unseen OOS (8 Disciplines)** | N = 261 (zero training overlap) | **0.8599 AUROC** | +0.0765 vs prior release (95% CI [+0.0478, +0.1088], p < 0.0001); Brier 0.2403 -> 0.1699 |
| **Cohort A: Mature Unretracted Disputed vs Landmarks** | N = 57 (34 disputed vs 23 breakthroughs) | **0.9054 AUROC** | 91.3% breakthrough recall (21/23), 0.0% breakthrough false direct-audit rate (0/23), Disputed FPR 23.5% (8/34) |
| **Cohort D: Strictly Preprint-Masked Day-0** | N = 80 (0 cites, 0 IF, 0 indexed refs) | **0.8056 AUROC** | +0.2673 lift from 0.5381 (95% CI [+0.1641, +0.3606], p < 0.0001); Brier 0.4790 -> 0.2600 |
| **LLM Memorization Leakage Audit (De-Identified)** | N = 219 cross-discipline papers | **99.3% leakage** | 136 of 137 famous papers recognized by frontier LLMs despite stripped titles, authors, venues, and 50+ entity names |

## 3. Concrete Live Verification Evidence

| Failure Mode / Capability | Public Example | Verified NDI v2.5.2 Outcome |
|---|---|---|
| **Mature Unretracted Disputed Claims (High-Citation Traps)** | `Cohort A (N = 57: 34 unretracted disputed vs 23 citation-matched breakthroughs)` | 0.9054 AUROC (Brier 0.1307); 91.3% breakthrough recall (21/23); 0.0% breakthrough false direct-audit rate; disputed FPR cut to 23.5% (8/34). |
| **Unrefereed Hype Preprints vs Peer-Accepted Preprints** | `Mature unrefereed hype preprints vs arXiv:2612.46947 (Phys. Rev. D)` | Unrefereed hype preprints stay flagged (22.99), withdrawn preprints stay at 1.0 (15/15 caught), while peer-accepted preprints recover cleanly via published-DOI bridging (19.69 -> 68.95). |
| **Zero-Semantic-Scholar-Dependency Audit Resilience** | `EDGES 21-cm (doi:10.1038/nature25792) & NGC1052-DF2 (doi:10.1038/nature25767)` | OpenCitations Index v2 + Publisher-Prioritized Meta v1 surfaces primary Nature, Nature Astronomy, and MNRAS refutations in seconds with zero single-vendor rate-limit collapse. |
| **Live 5-Layer Cross-Discipline Discovery Registry** | `360 API-verified discoveries across all 8 disciplines` | 100.00% 5-layer completeness: 2,819 primary sources, 2,063 quote-locked claims, and 2,963 Depth 1-3 citation lineage edges accessible via web, REST, Python SDK, and MCP. |

## 4. How Your Team Can Test & Integrate Today (Zero Auth Required)

1. Run an instant Day-0 or post-publication check on any founder's flagship DOI, arXiv ID, bioRxiv/medRxiv ID, or ChemRxiv ID at https://newscience.ac/discoveries (zero login required).
2. Challenge your technical diligence partners with our 10-minute blinded two-arm concordance protocol across all 8 disciplines (https://newscience.ac/validation, OSF doi:10.17605/OSF.IO/9ER4V).
3. Plug live scientific verification straight into IC memos and AI research agents via REST (POST https://newscience.ac/api/v1/evaluate-paper), PyPI (pip install newscience v0.2.0), or Official MCP (ac.newscience/scientific-discovery-evaluator).
4. Onboard investment teams via Pro or Institutional plans (https://newscience.ac/pricing) or procure directly on existing cloud spend via AWS Marketplace (https://aws.amazon.com/marketplace/pp/prodview-rtsgilmsydihm).

- **Live Paper Evaluator:** `https://newscience.ac/discoveries?utm_source=vertical_dossier&utm_medium=pdf&utm_campaign=ndi_v252_deeptech_vc`
- **Blinded 8-Discipline Validation Workbench:** `https://newscience.ac/validation?utm_source=vertical_dossier&utm_medium=pdf&utm_campaign=ndi_v252_deeptech_vc`
- **Pro & Institutional Plans:** `https://newscience.ac/pricing?utm_source=vertical_dossier&utm_medium=pdf&utm_campaign=ndi_v252_deeptech_vc`
- **AWS Marketplace (Institutional):** `https://aws.amazon.com/marketplace/pp/prodview-rtsgilmsydihm`
- **Developer Interfaces:** REST `POST https://newscience.ac/api/v1/evaluate-paper` | PyPI `pip install newscience` (`v0.2.0`) | Official MCP `ac.newscience/scientific-discovery-evaluator` (`v1.0.0`)

## 5. IP Boundary & Open-Science Transparency
NewScience publishes complete blinded evaluation kits (CC BY 4.0), live verifiable DOIs, and out-of-sample benchmark metrics while retaining calibrated server-side scoring weights, normalization constants, and internal model parameters as protected intellectual property of O-mega Enterprise, Inc.

## 6. Primary References

1. Markov, I. L. (2024). The false dawn: Reevaluating Google's reinforcement learning for chip macro placement. Commun. ACM, 67(10), 40-49. doi:10.1145/3664804
2. Park, M., Leahey, E., & Funk, R. J. (2023). Papers and patents are becoming less disruptive over time. Nature, 613, 138-144. doi:10.1038/s41586-022-05543-x
3. Cheetham, A. K., & Seshadri, R. (2024). Artificial Intelligence Driving Materials Discovery? Chem. Mater., 36(8), 3490-3495. doi:10.1021/acs.chemmater.4c00643
4. NewScience Pre-Registered Protocol NDI-BC-2026-01 (2026). OSF doi:10.17605/OSF.IO/9ER4V | Zenodo doi:10.5281/zenodo.25804151 | MetaArXiv https://osf.io/preprints/metaarxiv/akrx3_v1
