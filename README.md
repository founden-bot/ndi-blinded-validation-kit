# NewScience Pre-Registered Blinded Concordance Evaluation Kit (`NDI-BC-2026-01`)

This repository packet contains the public, zero-leak evaluation materials for **Protocol NDI-BC-2026-01**: an independent blinded concordance study testing whether structured multi-layer prior-work lineage and citing-literature audit dossiers improve scientific diligence over standard bibliographic search across 8 scientific disciplines.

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

- **Interactive Browser Workbench:** `https://newscience.ac/validation`
- **Methodology Overview:** `https://newscience.ac/methodology`
- **Direct Research Inquiries / R&D Pilots:** `hello@newscience.ac`

License: **CC BY 4.0** (evaluation protocol and public bibliographic provenance packet).
