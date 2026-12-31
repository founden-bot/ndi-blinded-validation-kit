# NDI v2.5.2 Commercial R&D Proof Dossier: Biology, Pharma & Clinical Literature Verification

**Publisher:** NewScience (`https://newscience.ac`) | Operated by O-mega Enterprise, Inc. (United States) | Contact: `hello@newscience.ac`  
**Intended Audience:** Pharma R&D scouts, biotech translational leads, clinical diligence teams, and biomedical preprint evaluators  
**Release & Open Validation Links:** NDI v2.5.2 (Dec 31, 2026) | Pre-Registered Protocol `NDI-BC-2026-01` (`doi:10.17605/OSF.IO/9ER4V`) | Zenodo Kit (`doi:10.5281/zenodo.25804151`) | MetaArXiv Preprint (`https://osf.io/preprints/metaarxiv/akrx3_v1`)

## 1. The Diligence Failure Mode
Biopharma scouting and translational diligence teams routinely review high-profile target, biomarker, and AI-biology preprints long before formal replication or retraction catches up. Standard citation volume and journal prestige fail when overstated biomedical claims in premier venues draw large waves of skeptical or refuting citations without ever being retracted (for example, Haibe-Kains et al., Nature 2020), while newly posted bioRxiv and medRxiv manuscripts frequently lack complete index references in mainstream bibliometric APIs.

## 2. Verified NDI v2.5.2 Empirical Proof (Zero Private Weights Exposed)
NewScience NDI v2.5.2 combines zero-LLM-memory structural and primary-deposition verification with throttling-resilient multi-source citing-literature auditing (OpenCitations Index v2, publisher-prioritized OpenCitations Meta v1, Europe PMC, Crossref, and arXiv) plus live preprint-to-journal DOI bridging. Across N = 261 strictly unseen papers spanning 8 disciplines, NDI v2.5.2 achieved 0.8599 out-of-sample AUROC (+0.0765 vs prior release, 95% CI [+0.0478, +0.1088], paired bootstrap p < 0.0001; Brier reduced from 0.2403 to 0.1699).

| Benchmark Cohort | Scope | Headline Result | Key Verification Signal |
|---|---|---|---|
| **Combined Strictly Unseen OOS (8 Disciplines)** | N = 261 (zero training overlap) | **0.8599 AUROC** | +0.0765 vs prior release (95% CI [+0.0478, +0.1088], p < 0.0001); Brier 0.2403 -> 0.1699 |
| **Cohort A: Mature Unretracted Disputed vs Landmarks** | N = 57 (34 disputed vs 23 breakthroughs) | **0.9054 AUROC** | 91.3% breakthrough recall (21/23), 0.0% breakthrough false direct-audit rate (0/23), Disputed FPR 23.5% (8/34) |
| **Cohort D: Strictly Preprint-Masked Day-0** | N = 80 (0 cites, 0 IF, 0 indexed refs) | **0.8056 AUROC** | +0.2673 lift from 0.5381 (95% CI [+0.1641, +0.3606], p < 0.0001); Brier 0.4790 -> 0.2600 |
| **LLM Memorization Leakage Audit (De-Identified)** | N = 219 cross-discipline papers | **99.3% leakage** | 136 of 137 famous papers recognized by frontier LLMs despite stripped titles, authors, venues, and 50+ entity names |

## 3. Concrete Live Verification Evidence

| Failure Mode / Capability | Public Example | Verified NDI v2.5.2 Outcome |
|---|---|---|
| **bioRxiv Preprint-to-Journal Lineage Recovery** | `doi:10.1101/2023.07.03.547492 -> doi:10.1016/j.cub.2024.01.041` | Resolved unindexed preprint metadata to Current Biology (150 verified references), eliminating false Day-0 collapse (live NDI 61.39). |
| **High-Confidence Verified AI Biology Landmark** | `AlphaGenome (live 5-layer registry + live evaluator)` | Maintains top-band verification (~95+) with 0.0% breakthrough false direct-audit rate (0/23 verified landmarks misflagged in Cohort A). |
| **Unretracted Disputed Claims vs Citation-Matched Landmarks** | `Cohort A (N = 57: 34 unretracted disputed vs 23 breakthroughs)` | Achieved 0.9054 AUROC (Brier 0.1307), 91.3% breakthrough recall (21/23), and cut disputed false-positive rate to 23.5% (8/34) independent of Semantic Scholar throttling. |
| **Withdrawn Preprint Detection Missed by Mainstream Indexes** | `2025-2026 withdrawn preprint suite (e.g., arXiv:2612.24539)` | Caught 15/15 withdrawn preprints (withdrawn arXiv:2612.24539 held at NDI 1.0) even where upstream citation indexes still list them active. |

## 4. How Your Team Can Test & Integrate Today (Zero Auth Required)

1. Screen any candidate target, modality, or AI-biology DOI, bioRxiv/medRxiv ID, or PMID with zero sign-up at https://newscience.ac/discoveries.
2. Inspect 5-layer primary evidence across 360 API-verified discoveries (2,819 primary sources, 2,063 quote-locked claims, 2,963 Depth 1-3 citation lineage edges) plus ClinicalTrials.gov v2 and Europe PMC linkages.
3. Audit how NDI v2.5.2 performs blind against standard bibliographic metadata on Biology & Medicine cases in 10 minutes via Protocol NDI-BC-2026-01 (https://newscience.ac/validation, OSF doi:10.17605/OSF.IO/9ER4V).
4. Integrate automated pre-readout and licensing diligence directly via REST (POST https://newscience.ac/api/v1/evaluate-paper), Python (pip install newscience v0.2.0), Official MCP (ac.newscience/scientific-discovery-evaluator), or Institutional procurement on AWS Marketplace.

- **Live Paper Evaluator:** `https://newscience.ac/discoveries?utm_source=vertical_dossier&utm_medium=pdf&utm_campaign=ndi_v252_bio_pharma`
- **Blinded 8-Discipline Validation Workbench:** `https://newscience.ac/validation?utm_source=vertical_dossier&utm_medium=pdf&utm_campaign=ndi_v252_bio_pharma`
- **Pro & Institutional Plans:** `https://newscience.ac/pricing?utm_source=vertical_dossier&utm_medium=pdf&utm_campaign=ndi_v252_bio_pharma`
- **AWS Marketplace (Institutional):** `https://aws.amazon.com/marketplace/pp/prodview-rtsgilmsydihm`
- **Developer Interfaces:** REST `POST https://newscience.ac/api/v1/evaluate-paper` | PyPI `pip install newscience` (`v0.2.0`) | Official MCP `ac.newscience/scientific-discovery-evaluator` (`v1.0.0`)

## 5. IP Boundary & Open-Science Transparency
NewScience publishes complete blinded evaluation kits (CC BY 4.0), live verifiable DOIs, and out-of-sample benchmark metrics while retaining calibrated server-side scoring weights, normalization constants, and internal model parameters as protected intellectual property of O-mega Enterprise, Inc.

## 6. Primary References

1. Haibe-Kains, B. et al. (2020). Transparency and reproducibility in artificial intelligence. Nature, 586, E14-E16. doi:10.1038/s41586-020-2766-y
2. Wang, H. et al. (2023). Scientific discovery in the age of artificial intelligence. Nature, 620, 47-60. doi:10.1038/s41586-023-06221-2
3. NewScience Pre-Registered Protocol NDI-BC-2026-01 (2026). OSF doi:10.17605/OSF.IO/9ER4V | Zenodo doi:10.5281/zenodo.25804151 | MetaArXiv https://osf.io/preprints/metaarxiv/akrx3_v1
