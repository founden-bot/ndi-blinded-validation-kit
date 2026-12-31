# NDI v2.5.2 Commercial R&D Proof Dossier: Materials, Chemistry & Energy Discovery Verification

**Publisher:** NewScience (`https://newscience.ac`) | Operated by O-mega Enterprise, Inc. (United States) | Contact: `hello@newscience.ac`  
**Intended Audience:** Materials science, chemistry, battery, catalysis, climate, and energy R&D teams and corporate scouting groups  
**Release & Open Validation Links:** NDI v2.5.2 (Dec 31, 2026) | Pre-Registered Protocol `NDI-BC-2026-01` (`doi:10.17605/OSF.IO/9ER4V`) | Zenodo Kit (`doi:10.5281/zenodo.25804151`) | MetaArXiv Preprint (`https://osf.io/preprints/metaarxiv/akrx3_v1`)

## 1. The Diligence Failure Mode
Corporate materials, chemistry, and energy R&D scouts face a surge of AI-predicted crystal structures, autonomous-synthesis claims, and early preprints whose computational benchmarks fail physical synthesis or independent replication. Published audits in Chemistry of Materials (Cheetham & Seshadri, 2024) and Chem (Leeman et al., 2024) demonstrated that high-profile AI materials claims can accumulate hundreds of citations while failing stability, novelty, and synthesis checks. Simultaneously, brand-new ChemRxiv and arXiv preprints frequently lack indexed reference graphs on Day 0, breaking standard automated triage.

## 2. Verified NDI v2.5.2 Empirical Proof (Zero Private Weights Exposed)
NewScience NDI v2.5.2 separates independently corroborated discoveries from overstated or unindexed claims without relying on LLM pretraining memory (where frontier models recognized 136 of 137, or 99.3%, of de-identified famous papers). On strictly unseen 8-discipline benchmarks (N = 261), NDI v2.5.2 reached 0.8599 AUROC (p < 0.0001; Brier 0.1699), lifted strictly preprint-masked Day-0 evaluation (Cohort D, N = 80, zero citations, zero journal IF, zero indexed references) from 0.5381 to 0.8056 AUROC (+0.2673, p < 0.0001), and recovered live ChemRxiv and arXiv reference lineage.

| Benchmark Cohort | Scope | Headline Result | Key Verification Signal |
|---|---|---|---|
| **Combined Strictly Unseen OOS (8 Disciplines)** | N = 261 (zero training overlap) | **0.8599 AUROC** | +0.0765 vs prior release (95% CI [+0.0478, +0.1088], p < 0.0001); Brier 0.2403 -> 0.1699 |
| **Cohort A: Mature Unretracted Disputed vs Landmarks** | N = 57 (34 disputed vs 23 breakthroughs) | **0.9054 AUROC** | 91.3% breakthrough recall (21/23), 0.0% breakthrough false direct-audit rate (0/23), Disputed FPR 23.5% (8/34) |
| **Cohort D: Strictly Preprint-Masked Day-0** | N = 80 (0 cites, 0 IF, 0 indexed refs) | **0.8056 AUROC** | +0.2673 lift from 0.5381 (95% CI [+0.1641, +0.3606], p < 0.0001); Brier 0.4790 -> 0.2600 |
| **LLM Memorization Leakage Audit (De-Identified)** | N = 219 cross-discipline papers | **99.3% leakage** | 136 of 137 famous papers recognized by frontier LLMs despite stripped titles, authors, venues, and 50+ entity names |

## 3. Concrete Live Verification Evidence

| Failure Mode / Capability | Public Example | Verified NDI v2.5.2 Outcome |
|---|---|---|
| **Peer-Accepted Preprint Recovery via Published-DOI Bridge** | `arXiv:2612.46947 -> Phys. Rev. D (doi:10.1103/97vm-tftt)` | Recovered 65 verified Crossref references via native preprint-to-journal linking, lifting a collapsed score from 19.69 to 68.95 live. |
| **ChemRxiv Unindexed Preprint Recovery** | `doi:10.26434/chemrxiv.15014763/v2` | Eliminated false zero-reference floor crush on unindexed chemistry preprints (resolved cleanly to 20.03 without inflating withdrawn claims). |
| **Semantic-Scholar-Independent Physical-Science Refutation Audit** | `EDGES 21-cm (doi:10.1038/nature25792) & NGC1052-DF2 (doi:10.1038/nature25767)` | OpenCitations Index v2 + Meta v1 surfaced Hills 2018 (Nature), SARAS-3 2022 (Nature Astronomy), and Trujillo 2019 (MNRAS) live with zero Semantic Scholar dependency. |
| **Withdrawn Preprint Catch Rate** | `2025-2026 withdrawn preprint cohort (e.g., arXiv:2612.24539)` | 15/15 withdrawn preprints flagged cleanly (arXiv:2612.24539 held at NDI 1.0) even when OpenAlex still reports them active. |

## 4. How Your Team Can Test & Integrate Today (Zero Auth Required)

1. Paste any ChemRxiv, arXiv, or journal DOI into https://newscience.ac/discoveries to check primary-artifact corroboration, 2-hop prior-work lineage, and citing-literature audits.
2. Explore 360 API-verified 5-layer discoveries spanning Materials & Chemistry, Earth & Climate, Physics & Fusion, and 5 additional disciplines (100.00% 5-layer completeness).
3. Benchmark NDI v2.5.2 blind against standard citation triage on Materials & Chemistry or Earth & Climate pairs in 10 minutes at https://newscience.ac/validation (OSF doi:10.17605/OSF.IO/9ER4V).
4. Embed automated pre-licensing and R&D scouting checks via REST (POST https://newscience.ac/api/v1/evaluate-paper), Python (pip install newscience v0.2.0), Official MCP (ac.newscience/scientific-discovery-evaluator), or AWS Marketplace.

- **Live Paper Evaluator:** `https://newscience.ac/discoveries?utm_source=vertical_dossier&utm_medium=pdf&utm_campaign=ndi_v252_materials_chem_energy`
- **Blinded 8-Discipline Validation Workbench:** `https://newscience.ac/validation?utm_source=vertical_dossier&utm_medium=pdf&utm_campaign=ndi_v252_materials_chem_energy`
- **Pro & Institutional Plans:** `https://newscience.ac/pricing?utm_source=vertical_dossier&utm_medium=pdf&utm_campaign=ndi_v252_materials_chem_energy`
- **AWS Marketplace (Institutional):** `https://aws.amazon.com/marketplace/pp/prodview-rtsgilmsydihm`
- **Developer Interfaces:** REST `POST https://newscience.ac/api/v1/evaluate-paper` | PyPI `pip install newscience` (`v0.2.0`) | Official MCP `ac.newscience/scientific-discovery-evaluator` (`v1.0.0`)

## 5. IP Boundary & Open-Science Transparency
NewScience publishes complete blinded evaluation kits (CC BY 4.0), live verifiable DOIs, and out-of-sample benchmark metrics while retaining calibrated server-side scoring weights, normalization constants, and internal model parameters as protected intellectual property of O-mega Enterprise, Inc.

## 6. Primary References

1. Cheetham, A. K., & Seshadri, R. (2024). Artificial Intelligence Driving Materials Discovery? Chem. Mater., 36(8), 3490-3495. doi:10.1021/acs.chemmater.4c00643
2. Leeman, J. et al. (2024). Challenges in high-throughput inorganic materials prediction and autonomous synthesis. Chem, 10(6), 1656-1678. doi:10.1016/j.chempr.2024.02.011
3. NewScience Pre-Registered Protocol NDI-BC-2026-01 (2026). OSF doi:10.17605/OSF.IO/9ER4V | Zenodo doi:10.5281/zenodo.25804151 | MetaArXiv https://osf.io/preprints/metaarxiv/akrx3_v1
