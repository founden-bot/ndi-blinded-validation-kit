# NewScience Pre-Synthesis Inorganic Materials & Global Patent FTO Audit Kit

Live zero-login 7-registry verification tool: https://newscience.ac/materials-diligence
Streamable HTTP MCP server (`check_materials_diligence`): https://newscience.ac/api/mcp/scientific-discovery
OpenAPI 3.1 spec: https://newscience.ac/api/v1/openapi.json

## What This Kit Does

Before committing USD 50,000 to USD 500,000 to wet-lab synthesis or backing an AI-materials startup, teams need to reconcile exact stoichiometric inorganic compositions strictly prior to a cutoff date (`T0`) across **seven live primary registries**:

1. **Crystallography Open Database (COD)** (experimental crystal structures)
2. **Materials Project (OPTIMADE)** (DFT structures & convex hull)
3. **Alexandria PBE (OPTIMADE)** (DFT structures & convex hull)
4. **Open Quantum Materials Database (OQMD)** (DFT + ICSD tags)
5. **NIST JARVIS-DFT** (DFT structures & hull)
6. **USPTO Patent Public Search (`USPAT` + `US-PGPUB`)** (subscript-aware `.sub.` queries, verbatim Claim-1 extraction, and 20-year statutory term triage under 35 U.S.C. 154(a)(2))
7. **Global Patent Families (EPO / WIPO / JP / KR / CN via NCBI PubChem)** (strict `Publication Date < T0` filtering via PUG View + global family expansion)

## Quick Start (Zero-Dependency Python CLI)

Check a single composition (e.g., Nature A-Lab target `Y3In2Ga3O12` or pure EPO blind spot `Cu2B2O5`):

```bash
python3 materials_fto_client.py Y3In2Ga3O12 --cutoff 2023-11-29
python3 materials_fto_client.py Cu2B2O5 --cutoff 2026-12-31
```

Run a 1 to 5 formula candidate slate and export a sourced Markdown diligence memo:

```bash
python3 materials_fto_client.py Y3In2Ga3O12 Cu2B2O5 Li6PS5Cl YbMoO4 "Sr4Pr(BiO4)3" --cutoff 2026-12-31 --memo fto_memo.md
```

Or connect any MCP-compatible coding or research agent using `mcp_config_example.json`.

## Verified Non-Bio Benchmarks (Method-Level Summary, 2 Jan 2027)

Every benchmark below enforces strict pre-T0 timestamps, exact matched controls, zero overlap between cohorts, and independent raw-data verification. Proprietary scoring weights and full raw archives stay private on NewScience servers.

| Benchmark | Scope & Cohort | Primary-Source Result | Frontier AI / Baseline Comparison |
| --- | --- | --- | --- |
| **MAT-REG-27** | N = 100 unseen arXiv crystal claims (38 papers, 5 domains) | **100.0% recall (30/30) at 0/70 FP**; COD holdout AUROC **0.9044** | **+73.3 pp** vs live web AI (26.7%, McNemar p = 4.77e-7) |
| **MAT-PAT-27** | N = 80 unseen arXiv claims + subscript USPTO prior art (61 papers) | **100.0% recall (30/30) at 0/50 FP**; **7/7** exact pre-T0 patent IDs | **+40.0 pp** vs live web AI (60.0%, p = 0.000488; 0/7 exact IDs) |
| **MAT-FTO-27** | N = 80 real USPTO inorganic patents (Claim-1 scope + 20-yr term) | **97.5% (78/80)** 3-class FTO acc; **100.0% (80/80)** active-in-claims | **+33.8 pp** vs live web AI (63.8%, p = 1.49e-8); **+28.8 pp** vs regex (68.8%, p = 2.38e-7) |
| **MAT-GLOB-FTO-27 (Track 1)** | N = 62 exact 1:1 matched pure non-US patent blind spots (BLIND TEST N = 40) | **BLIND TEST 100.0% (40/40)**, **100.0%** exact non-US IDs, **0** unsupported | **+7.5 pp** vs live web AI (92.5%, McNemar p = 0.2500); **+50.0 pp** vs US-only USPTO |
| **MAT-GLOB-FTO-27 (Track 2)** | 70 granted inorganic USPATs expanded via PubChem Global Families | **26/40 (65.0%)** non-US counterparts; **19/40 (47.5%)** granted non-US; **34/40 (85.0%)** earlier foreign priority (median 364 days) | Expands A-Lab `Y3In2Ga3O12` (`US-11328911-B2`) to granted `CN/JP/KR/TW` + `WO` |
| **PROSP-MAT-27 (Sealed)** | N = 50 unseen arXiv claims across 44 papers locked 2027-01-02 | Cryptographically sealed for Q2/H2 2027 adjudication | Cohort SHA-256: `355773a9dc1aa3f3...`; Predictions SHA-256: `908d5b600865177b...` |

### Strict Zero-Unsupported-Citation Audit (MAT-GLOB-FTO-27)

- **Full Cohort (N = 62):** Global FTO Engine **100.0% (62/62)** vs Live Web AI **72.6% (45/62)** (**+27.4 pp**, discordant 17 vs 0, exact McNemar **p = 1.53e-5**), because Live Web AI emitted **19 of 58 (32.8%)** unsupported cited patent numbers vs **0 of 54 (0.0%)** for primary-source global retrieval.
- **Locked Blind TEST (N = 40):** Global FTO Engine **100.0% (40/40)** vs Live Web AI **77.5% (31/40)** (**+22.5 pp**, discordant 9 vs 0, **p = 0.00391**).

## Transparent Boundaries

- Raw pre-filing formula patent counts alone do not predict USPTO prosecution grant outcomes (2018-2020 N = 52 applications, AUROC 0.560, p = 0.489) because most granted materials patents claim coatings, dopants, or processes rather than base stoichiometry.
- Inter-registry convex hull distance alone gave only directional separation on Nature A-Lab wet-lab failure (AUROC 0.606, p = 0.123, N = 54).
- Global non-US PubChem patent indexing covers 57.1% of granted inorganic USPATs directly by publication number; standalone non-English JP/KR filings without English abstracts or PCT counterparts remain partially under-indexed without commercial patent office keys.

## Request a Free 5-Formula Blinded Audit

Materials R&D groups, computational-materials labs, and deep-tech investors can test 1 to 5 formulas live with zero login at https://newscience.ac/materials-diligence or request a blinded 5-formula pre-synthesis and global FTO memo (commercial slates USD 499 to USD 1,500; annual API access USD 15,000 to USD 30,000).
