# PROSP-CAT-27: Cryptographic Prospective Commitment (Locked 2027-01-02 UTC)

## Overview
To settle AI-vs-AI predictive validity on biotech catalysts with zero pretraining memorization and zero web leakage (following the retrospective memorization findings in `PRED-CAT-27`), NewScience cryptographically sealed **N = 120 strictly upcoming 2027 biotech catalysts** on **2027-01-02 UTC**. Every event date is strictly after `2027-01-02` (`0` already-decided, terminated, or results-posted cases on T0).

## Cryptographic SHA-256 Commitments (Timestamped 2027-01-02 UTC)
| Artifact | SHA-256 |
|---|---|
| `prospcat27_cohort_locked.json` (120 strictly future 2027 catalysts) | `38043d7b17a78ba6869b6ebf93a77df186cdc9350fb4180d6e41af89b937101e` |
| `PROSPCAT27_FROZEN_2027_01_02.json` (complete frozen T0 primary-source tiers + plain, live-web, and tiered frontier AI predictions) | `4c605186b99db5a7f4855a5d43231884e39e10fc9417f3c7a4da139b944c8ae4` |
| `PROSPCAT27_ARCHIVE.tar.gz` (full audit bundle, protocol, and raw arm outputs) | `fac0ab8fc163feabd2a0c0955a809d9b460d5d42ae2f1f41af95e3df8926cc57` |

## Cohort & T0 Primary-Source Breakdown (Zero Proprietary Weights Exposed)
- **Total strictly prospective 2027 catalysts:** `120` (`37` JPM 2027 presenter catalysts + `83` additional Q1-Q4 2027 biotech catalysts)
  - **Stratum A (`fda_pdufa_2027`):** `83` upcoming FDA PDUFA decisions (`2027-01-10` through Q4 2027)
  - **Stratum B (`clinical_readout_2027`):** `37` live-verified prospective Phase 2/3 clinical readouts (`hasResults = false` on `2027-01-02`)
- **Primary-source risk tiering (strict Phase 2/3 interventional applicability):**
  - **Tier 1 (`Elevated clinical-execution risk`):** `45/120` (`26` prior finalized terminated Phase 2/3 trials; `27` FDAAA >12m overdue unposted Phase 2/3 trials)
  - **Tier 2 (`Disclosure / timing signal only`):** `21/120` (routine CT.gov completion/enrollment shifts, prior CRL resubmissions, EMA splits, or 3-month PDUFA extensions; zero Tier-1 clinical-execution flags)
  - **Clean (`No elevated registry flag`):** `54/120`
  - **Exact live EU-CTIS NCT matches:** `54/120`

## Frozen 2027-01-02 Frontier AI Baseline Summary (T0 Calibration Prior to Any Outcome)
All three arms ran on the exact same frontier model (`gemini-4-neon-low`) on `2027-01-02`:

| Arm | Completed | Offline Tool Leaks | Mean Fail Prob (All) | Tier 1 (Clinical-Execution) | Tier 2 (Disclosure Only) | Clean | Tier 1 - Tier 2 Spread |
|---|---|---|---|---|---|---|---|
| `PLAIN_PROSP_2027` (offline) | 120/120 | 0 | 25.48% | 26.36% | 19.14% | 27.2% | +7.22 pp |
| `WEB_PROSP_2027` (live web search) | 120/120 | n/a (web used: 120/120) | 23.76% | 25.18% | 16.38% | 25.44% | +8.80 pp |
| `NS_TIERED_PROSP_2027` (tiered primary-source packet) | 120/120 | 0 | 30.46% | 42.31% | 15.86% | 26.26% | +26.45 pp |

- Live web search Tier-1 clinical-execution flag discovery rate (`WEB_PROSP_2027` independently reporting a prior terminated or FDAAA-unposted trial): **9/45 (20.0%)** (vs **9/75 (12.0%)** on non-Tier-1 catalysts).

## Pre-Registered Adjudication Checkpoints
- **Q1 2027 Interim Checkpoint:** April 2027
- **H1 2027 Interim Checkpoint:** July 2027
- **FY 2027 Final Adjudication:** January 2028
- **Adjudication rules & public methodology:** https://newscience.ac/validation
