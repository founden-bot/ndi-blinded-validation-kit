# Pre-Registered Protocol: Cross-Disciplinary Blinded Concordance Evaluation of AI-Accelerated Scientific Discovery Verification (`NDI-BC-2026-01`)

- **Protocol ID:** `NDI-BC-2026-01`
- **Version:** `1.1.1` (Amended 2027-01-01 UTC, before any rating was received; pre-registered as `1.0.0` on 2026-12-30 UTC, see Sections 7 and 8)
- **Sponsor / Research Platform:** NewScience (`https://newscience.ac`)
- **Disciplines Covered (8):** Biology & Medicine, Materials & Chemistry, Computer Science & Systems, Earth & Climate, Physics & Fusion, Neuroscience, Astronomy & Astrophysics, Mathematics & Algorithms
- **Sealed Answer Key SHA-256 Commitment:** `01db7af88fe455a8893b9eb2ad059dea9872e4c6004b9330d90dfef3d3dae997`
- **License (Evaluation Kit & Protocol):** CC BY 4.0

---

## 1. Scientific Rationale & Thin Method-Level Proof Summary

Evaluating whether an AI-accelerated scientific claim represents an independently verifiable breakthrough or an overstated, irreproducible, or refuted result is an acute bottleneck for domain scientists, metascience researchers, research funders, and R&D diligence teams. Citation counts and journal prestige fail sharply when high-profile publications in *Nature* or *Science* are later audited, disputed, or retracted (for example, Cheetham & Seshadri, *Chem. Mater.* 2024, `doi:10.1021/acs.chemmater.4c00643`; Leeman et al., *Chem* 2024, `doi:10.1016/j.chempr.2024.02.011`; Markov, *Commun. ACM* 2024, `doi:10.1145/3664804`; Haibe-Kains et al., *Nature* 2020, `doi:10.1038/s41586-020-2766-y`).

The platform's own scores have been tested by computer, and the results below were corrected on 1 January 2027:

- **On papers the score was not calibrated on:** AUROC `0.86` on `N = 261` papers, well-known breakthroughs next to disputed or retracted papers. None of them was among the `219` papers used for calibration. The score reads what other scientists have since published about a claim.
- **It does not predict.** On `420` biomedical papers retracted in November and December 2026, next to `420` random papers and scored only on what was public on 31 October 2026, it reached `0.54`. Publication counts reached `0.64` and one plain question to an AI model about the abstract reached `0.80`.
- **Withdrawn figures.** Versions `1.0.0` and `1.1.0` of this protocol gave `0.9582`, `0.9716`, `0.9289` and `0.9688` in this section and compared them with citation counts, journal prestige and a single AI question. They were measured within the `219` calibration papers, so they were too high, and the comparisons do not hold for new papers.

Computational benchmarks alone cannot verify real-world scientific utility. This protocol pre-registers an **external, blinded concordance evaluation** with independent domain scientists, metascience/scientometrics researchers, and commercial R&D scouts to test whether NewScience's structured multi-layer lineage and audit dossiers genuinely outperform standard bibliographic search in human diligence decisions.

---

## 2. Commercial IP & Zero-Leak Disclosure Boundary

To enable rigorous independent scientific auditing while protecting commercial scoring IP:

1. **What IS Disclosed Openly (Thin Method-Level Credibility Proof):**
   - The pre-registered study design, endpoints, and statistical analysis plan in this document.
   - All 16 primary-API-verified papers (DOIs, venues, years, OpenAlex citation/reference counts) and every primary peer-reviewed audit or replication DOI (`Layer 1` to `Layer 3` provenance).
   - AI-role attribution tiers grounded in Wang et al. (*Nature* 2023, `doi:10.1038/s41586-023-06221-2`).
   - Cryptographic SHA-256 commitment to the sealed blinding key (`01db7af88fe455a8893b9eb2ad059dea9872e4c6004b9330d90dfef3d3dae997`) published prior to external reviewer data collection.
2. **What Remains Strictly Private (Zero-Leak Boundary):**
   - Proprietary calibrated `NDI v2.0` / `v2.1` feature weights, regression coefficients, standardization constants, and internal server-only scoring formulas (`apps/app/src/lib/science/ndi-v2-engine.ts`, `import "server-only"`).
   - Full private `N = 219` calibrated training/calibration score tables.
   - Unblinded arm assignments and ground-truth stratum keys until post-study unblinding.

---

## 3. Study Design & Blinding Procedure

### 3.1 Case Panel (16 Cases Across 8 Disciplines)
The evaluation kit (`BLINDED_DOSSIERS_16_CASES.json` and `BLINDED_DOSSIERS_16_CASES.md`) contains **16 primary-API-verified scientific papers** (`CASE-01` through `CASE-16`), comprising exactly **2 cases per discipline** across all 8 disciplines:
- 1 independently verified breakthrough (AI-accelerated across Tiers 1 to 3), and
- 1 hard negative control (high-prestige disputed/audited AI claim, formally retracted landmark, or formally retracted AI paper).

Cases are shuffled across `CASE-01` to `CASE-16` so reviewers cannot infer alternating order or stratum labels.

### 3.2 Randomized Two-Arm Crossover Blinding
For each case, reviewers inspect two unlabeled, brand-stripped briefings side by side (**Briefing Arm A** and **Briefing Arm B**):
- **Control Arm (Standard Literature & Bibliometric Summary):** Paper title, DOI, publication year, venue, open-access status, OpenAlex citation count, reference count, and headline summary, representing standard search/bibliometric triage.
- **Intervention Arm (Structured Multi-Layer Lineage & Audit Dossier):** The same bibliographic metadata augmented with Layer-1 live API verification, Layer-2 AI-role attribution, Layer-3 2-hop prior-work lineage footprint, and Layer-3 independent citing-literature audit/replication references (no verdict of the platform's own, no numerical model weights and no brand name).

Assignment to Arm A vs Arm B is pairwise balanced within each discipline (8 cases place the structured dossier in Arm A; 8 cases place it in Arm B) via a deterministic seed stored exclusively in the sealed answer key.

### 3.3 Reviewer Tracks
- **Quick Domain Audit (~10 minutes):** Reviewer selects their primary discipline and scores the 2 blinded cases in that field.
- **Cross-Discipline Metascience / R&D Scout Audit (~25 to 40 minutes):** Reviewer scores 8 cases (1 per discipline) or all 16 cases.

---

## 4. Pre-Registered Endpoints & Decision Criteria

### Primary Endpoints
1. **Decision-Useful Concordance Rate (`E1`):** Share of blinded case ratings where the reviewer classifies the paper concordantly with verified post-publication ground truth AND rates the intervention arm as providing more decision-useful evidence than the control arm (or tie on obvious landmarks).
   - **Pre-registered success gate:** `>= 70%` decision-useful concordance across `>= 3` independent external domain scientists or metascience researchers, OR `>= 1` verified catch per reviewer of a disputed/overstated claim that standard bibliographic cues would not flag.
2. **Blinded Arm Preference (`E2`):** Proportion of non-tied cases where reviewers prefer the intervention arm over the standard bibliographic control arm, tested via two-sided exact binomial test (`alpha = 0.05`).

### Secondary Endpoints
3. **Decision-Change Rate (`E3`):** Share of cases where the reviewer reports that one arm surfaced an independent audit, retraction, or prior-work lineage gap that would change a research, funding, or R&D diligence decision (McNemar's paired test comparing Arm Intervention vs Arm Control).
4. **Inter-Rater Reliability (`E4`):** Cohen's / Fleiss' kappa across reviewers evaluating overlapping cases.
5. **Time-to-Verdict (`E5`):** Reviewer-reported minutes per case (paired Wilcoxon signed-rank test where applicable) and structured qualitative critique of false positives, missed audits, or formatting gaps.

### Pre-Registered Kill / Rebuild Criterion
If independent blinded domain reviewers judge the structured multi-layer dossiers no more actionable than standard OpenAlex/Google Scholar bibliographic metadata (preference rate not exceeding 50% or concordance `< 70%`), NewScience will halt external outreach on the current dossier format and rebuild around the specific verification gaps documented by reviewers.

---

## 5. Submission Channels

External reviewers may submit completed evaluations through either:
1. **Live Interactive Workbench:** `https://newscience.ac/validation` (select discipline, inspect blinded Arm A vs Arm B cards, and record structured ratings directly).
2. **Offline CSV Return:** Complete `SCORING_SHEET_TEMPLATE.csv` from this kit and return via `https://newscience.ac/validation` or direct research correspondence with NewScience (`hello@newscience.ac`).

Upon reaching `>= 3` completed independent audits, NewScience will publish an unblinded aggregate concordance summary and reveal the sealed key (`SHA-256: 01db7af88fe455a8893b9eb2ad059dea9872e4c6004b9330d90dfef3d3dae997`) so any third party can verify the blinding integrity.

---

## 6. Foundational References

1. Wang, H. et al. (2023). Scientific discovery in the age of artificial intelligence. *Nature*, 620, 47-60. `doi:10.1038/s41586-023-06221-2`
2. Park, M., Leahey, E., & Funk, R. J. (2023). Papers and patents are becoming less disruptive over time. *Nature*, 613, 138-144. `doi:10.1038/s41586-022-05543-x`
3. Uzzi, B., Mukherjee, S., Stringer, M., & Jones, B. (2013). Atypical combinations and scientific impact. *Science*, 342(6157), 468-472. `doi:10.1126/science.1240474`
4. Cheetham, A. K., & Seshadri, R. (2024). Artificial Intelligence Driving Materials Discovery? Perspective on the Article: Scaling Deep Learning for Materials Discovery. *Chemistry of Materials*, 36(8), 3490-3495. `doi:10.1021/acs.chemmater.4c00643`
5. Leeman, J. et al. (2024). Challenges in high-throughput inorganic materials prediction and autonomous synthesis. *Chem*, 10(6), 1656-1678. `doi:10.1016/j.chempr.2024.02.011`
6. Markov, I. L. (2024). The false dawn: Reevaluating Google's reinforcement learning for chip macro placement. *Communications of the ACM*, 67(10), 40-49. `doi:10.1145/3664804`
7. Haibe-Kains, B. et al. (2020). Transparency and reproducibility in artificial intelligence. *Nature*, 586, E14-E16. `doi:10.1038/s41586-020-2766-y`
8. Mignan, A., & Broccardo, M. (2019). One neuron versus deep learning in aftershock prediction. *Nature*, 574, E1-E3. `doi:10.1038/s41586-019-1582-8`
9. Snellen, I. A. G. et al. (2020). Re-analysis of the 267 GHz ALMA observations of Venus: No statistically significant detection of phosphine. *Astronomy & Astrophysics*, 644, L2. `doi:10.1051/0004-6361/202039559`

---

## 7. Amendment 1 (version 1.1.0, 1 January 2027)

Made on 1 January 2027 UTC, when 0 reviewers had rated a case. Arm assignments, cases, endpoints, success gate, kill criterion and the sealed answer key are unchanged.

1. **The briefings no longer state the platform's own verdict.** In version 1.0.0 the structured dossier ended with a line such as "Independently Replicated Breakthrough (L5)" or "Formally Retracted / Refuted". Reviewers are asked to classify the same paper, so that line gave them the answer and would have raised endpoint E1 without any reading. It is removed from all 16 cases.
2. **Eight dossiers now cite outside sources instead of the paper itself.** In version 1.0.0 the audit and replication reference of CASE-01, 03, 07, 08, 09, 10, 12 and 15 was the paper's own DOI (for CASE-08, the retracted article instead of its retraction notice). Their text is rewritten from sources by other groups, including what those sources found wanting. Where no outside replication was found, the dossier says so.
3. **Two statements in version 1.0.0 were wrong and are corrected.** CASE-07 said both planets passed independent validation; the statistical validation was in the paper itself. CASE-08 gave methodological and data integrity failures as the reason for the retraction; the notice names compromised editorial handling and peer review among the concerns in a guest-edited issue.

The OSF registration and the first Zenodo deposit (doi:10.5281/zenodo.25804151) hold version 1.0.0; this version is doi:10.5281/zenodo.25855026. Ratings made on version 1.0.0, if any arrive, will be reported separately.

## 8. Amendment 2 (version 1.1.1, 1 January 2027)

Made on 1 January 2027 UTC, when 0 reviewers had rated a case. Only the background in Section 1 changed. Its figures for the platform's own scores were too high and are replaced. Cases, briefings, arm assignments, endpoints, success gate, kill criterion and the sealed answer key are unchanged from version 1.1.0.
