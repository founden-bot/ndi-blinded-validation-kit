# PH23-CAT-27: Zero-Lookahead Phase 2/3 Clinical Readout Replication (2 January 2027)

Thin method-level summary. Proprietary feature weights (`w_base`, `w_full`) remain private.

## Study Design & Leakage Controls
- **Cohort:** `N = 380` concluded 2023-2026 industry Phase 2 and Phase 3 clinical trials (`190` failures vs `190` wins, exact `1:1` matched on phase, year bucket, and oncology; `0` NCT overlap and `0` drug overlap with `PRED-CAT-27` FDA PDUFAs/trials or `MAT-REG-27`).
- **Sponsor-disjoint blind holdout:** Split strictly by sponsor into `DEV` (`N = 182`, `81` companies) and `LOCKED BLIND TEST` (`N = 198`, `99` matched pairs across `91` completely unseen companies; `0` shared companies and `0` shared NCTs).
- **Strict pre-readout cutoff:** `T_cutoff = primary_completion_date - 14 days` (`0` timestamp lookahead violations across all `380` trials).

## Primary Results (Sponsor-Disjoint Blind TEST, `N = 198`)
- **Frozen DEV-locked execution model (`PH23_EXEC_v1`):** Lifted blind TEST AUROC from `0.5459` (covariate baseline) to `0.6040` (`Delta = +0.0581`, 2,000-draw pair-clustered bootstrap 95% CI `[+0.0003, +0.1187]`, `p = 0.0490`). Positive in `91 of 91` Leave-One-Company-Out folds (`min +0.0265`) and `6 of 6` Leave-One-Trial-Stratum-Out folds (`min +0.0400`). Reached `0.6251` on completed p-value readouts and `0.6874` on Phase 2.
- **Strict prior efficacy/safety termination on same drug (`S1_STRICT`):** `9 of 99` failures vs `2 of 99` wins on blind TEST (`81.8%` PPV, `OR = 4.09`, Fisher `p = 0.058` due to `5.6%` prevalence); pooled `N = 380`: `14 of 190` vs `4 of 190` (`77.8%` PPV, `OR = 3.40`, `p = 0.027`; `4 of 4` in 2025-2026).
- **Any prior non-COVID drug termination (`S2_ANY`):** `23 of 99` vs `12 of 99` on blind TEST (`65.7%` PPV, McNemar `p = 0.052`); pooled `N = 380`: `48 of 190` vs `22 of 190` (`68.6%` PPV, `OR = 2.55`, `p = 0.00085`).
- **Combined prior non-COVID drug termination or >=25% sponsor termination rate (`COMBO_ANY_SP25`):** `32 of 99` vs `19 of 99` on blind TEST (`62.7%` PPV, matched-pair McNemar `25 vs 12`, matched `OR = 2.08`, `p = 0.047`); pooled `N = 380`: `63 of 190` vs `32 of 190` (`66.3%` PPV, `OR = 2.43`, `p = 0.00035`).

## Refuted Candidates & Live JPM 2027 Product Alignment
- **Cleanly refuted on Phase 2/3 clinical readouts (excluded from readout Tier-1):**
  - Sponsor FDAAA `>12m` overdue unposted results (`51.6%` pooled PPV, `OR = 1.41`, `p = 0.239`)
  - Standalone sponsor termination rate `>=25%` (`OR = 1.45`, `p = 0.613`)
  - Open-label design (`OR = 0.79`, `p = 0.435`)
  - Routine completion-date slips on completed trials (`DEV AUROC = 0.5016`)
- **Live JPM 2027 Catalyst Risk Tiering (`https://newscience.ac/jpm-healthcare-conference-2027/briefing-book`):**
  - **FDA PDUFAs (`PRED-CAT-27`):** Tier-1 keeps prior terminated Phase 2/3 trial (`87.5%` CRL PPV, `p = 0.0022`) and FDAAA `>12m` overdue unposted results (`66.7%` pooled PPV, `p = 0.041`).
  - **Phase 2/3 Clinical Readouts (`PH23-CAT-27`):** Tier-1 keeps prior terminated Phase 2/3 trial on the same drug only (`81.8%` blind TEST failure PPV); FDAAA overdue is downgraded to Tier-2 (`Disclosure / timing signal only`).
  - **Live JPM counts:** `39` of `120` upcoming 2027 catalysts (`38` FDA PDUFAs + `1` Phase 2/3 readout) and `6` of `50` audited JPM presenter products carry live Tier-1 clinical-execution risk. The cryptographically sealed T0 `PROSP-CAT-27` benchmark (`45 / 21 / 54`, cohort SHA-256 `38043d7b...`, predictions SHA-256 `4c605186...`) remains untouched for prospective 2027 adjudication.

## Direct Links (Pre-JPM 2027)
- **Free Vertex JPM 2027 Excel & PDF sample + $149 Team Briefing Book (no subscription):** https://newscience.ac/jpm-healthcare-conference-2027/briefing-book
- **50-Product JPM 2027 Claim Diligence Hub:** https://newscience.ac/jpm-healthcare-conference-2027/claim-diligence
- **1-Minute Blinded Evidence Audit (`NDI-BC-2026-01`, no login required):** https://newscience.ac/validation
- **100/100 (A+) Zero-Auth JPM 2027 MCP Endpoint:** `https://newscience.ac/api/mcp/jpm-2027`
