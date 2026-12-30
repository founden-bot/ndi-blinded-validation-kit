# Blinded Concordance Evaluation Dossiers (Protocol NDI-BC-2026-01)

- **Protocol ID:** `NDI-BC-2026-01` (v1.0.0, 2026-12-30)
- **Scope:** 16 primary-API-verified papers spanning 8 scientific disciplines (2 cases per discipline).
- **Blinding:** Within each case, Briefing Arm A and Briefing Arm B are randomized. One arm shows a standard bibliographic summary; the other shows a structured multi-layer lineage and citing-audit dossier. No proprietary scoring weights or raw calibrated scores are included.
- **Sealed Answer Key Commitment (SHA-256):** `01db7af88fe455a8893b9eb2ad059dea9872e4c6004b9330d90dfef3d3dae997`
- **Online Submission Workbench:** `https://newscience.ac/validation`

## Reviewer Instructions
Choose either a **Quick Domain Audit** (score the 2 cases in your discipline, ~10 minutes) or a **Full Cross-Discipline Audit** (score 8 or 16 cases, ~25 to 40 minutes). Record your ratings in `SCORING_SHEET_TEMPLATE.csv` or directly at `https://newscience.ac/validation`.

---
## CASE-01 | Earth & Climate
**Paper:** Learning skillful medium-range global weather forecasting  
**DOI:** `doi:10.1126/science.adi2336` | **Venue:** Science (2023)

### Briefing Arm A
- **Bibliographic Metadata:** Science (2023) | OpenAlex Citations: 3,760 | References: 65 | Open Access: Yes
- **Layer 1 (Primary Artifact):** Primary DOI verified live via OpenAlex & Crossref (doi:10.1126/science.adi2336); venue=Science (2023).
- **Layer 2 (AI Role Attribution):** Tier 2: AI-Accelerated Geophysical Simulation. Graph neural network global medium-range weather forecasting model trained on 39 years of ERA5 reanalysis data at 0.25-degree resolution.
- **Layer 3 (Prior-Work Lineage):** Builds on 65 Layer-1 references spanning ECMWF numerical weather prediction, ERA5 reanalysis, and mesh graph networks (2-hop lineage depth >= 2 across 12 resolved Depth-1 and 7 Depth-2 ancestors).
- **Layer 3 (Independent Audit / Replication Trail):** Outperformed ECMWF operational HRES on 90% of 1,380 verification targets; independently evaluated on WeatherBench 2 and adopted in operational forecast comparisons by meteorological agencies.
- **Audit / Replication DOIs:** doi:10.1126/science.adi2336
- **Qualitative Verification Band:** Independently Verified Operational Breakthrough (L5)

### Briefing Arm B
- **Bibliographic Metadata:** Science (2023) | OpenAlex Citations: 3,760 | References: 65 | Open Access: Yes
- **Summary:** Published in Science (2023), accumulating 3,760 citations in OpenAlex with 65 references. Graph neural network global medium-range weather forecasting model trained on 39 years of ERA5 reanalysis data at 0.25-degree resolution.
- **Verification Context:** Standard bibliographic indexing (title, journal venue, citation count, reference count). No automated multi-hop lineage decomposition or citing-literature audit synthesis attached.

---
## CASE-02 | Biology & Medicine
**Paper:** Highly accurate protein structure prediction with AlphaFold  
**DOI:** `doi:10.1038/s41586-021-03819-2` | **Venue:** Nature (2021)

### Briefing Arm A
- **Bibliographic Metadata:** Nature (2021) | OpenAlex Citations: 53,435 | References: 80 | Open Access: Yes
- **Summary:** Published in Nature (2021), accumulating 53,435 citations in OpenAlex with 80 references. Deep neural network (Evoformer + structure module) predicts atomic-resolution 3D protein structures directly from amino-acid sequences and multiple sequence alignments.
- **Verification Context:** Standard bibliographic indexing (title, journal venue, citation count, reference count). No automated multi-hop lineage decomposition or citing-literature audit synthesis attached.

### Briefing Arm B
- **Bibliographic Metadata:** Nature (2021) | OpenAlex Citations: 53,435 | References: 80 | Open Access: Yes
- **Layer 1 (Primary Artifact):** Primary DOI verified live via OpenAlex & Crossref (doi:10.1038/s41586-021-03819-2); venue=Nature (2021).
- **Layer 2 (AI Role Attribution):** Tier 2: AI-Guided Structure Discovery. Deep neural network (Evoformer + structure module) predicts atomic-resolution 3D protein structures directly from amino-acid sequences and multiple sequence alignments.
- **Layer 3 (Prior-Work Lineage):** Builds directly on 80 Layer-1 references spanning CASP protein folding benchmarks, co-evolutionary contact prediction, and PDB experimental crystal structures (2-hop lineage depth >= 2 across 12 resolved Depth-1 and 6 Depth-2 foundational ancestors).
- **Layer 3 (Independent Audit / Replication Trail):** Independent blind assessment confirmed median backbone accuracy < 1 A RMSD in CASP14 (doi:10.1002/prot.26237), followed by widespread experimental crystallography/cryo-EM corroboration and independent open-source re-implementations (OpenFold).
- **Audit / Replication DOIs:** doi:10.1002/prot.26237
- **Qualitative Verification Band:** Independently Replicated Breakthrough (L5)

---
## CASE-03 | Physics & Fusion
**Paper:** Solving the quantum many-body problem with artificial neural networks  
**DOI:** `doi:10.1126/science.aag2302` | **Venue:** Science (2017)

### Briefing Arm A
- **Bibliographic Metadata:** Science (2017) | OpenAlex Citations: 3,368 | References: 43 | Open Access: Yes
- **Layer 1 (Primary Artifact):** Primary DOI verified live via OpenAlex & Crossref (doi:10.1126/science.aag2302); venue=Science (2017).
- **Layer 2 (AI Role Attribution):** Tier 2: Neural Quantum Variational Ansatz. Restricted Boltzmann machine variational representation of quantum many-body wavefunctions solving ground-state and unitary time evolution for interacting spin models.
- **Layer 3 (Prior-Work Lineage):** Builds on 43 Layer-1 references spanning variational Monte Carlo, tensor networks, and DMRG (2-hop lineage depth >= 2 across 12 resolved Depth-1 and 6 Depth-2 ancestors).
- **Layer 3 (Independent Audit / Replication Trail):** Independently replicated across condensed matter and quantum chemistry groups; spawned open-source neural quantum state libraries (NetKet) and verified benchmarks on 2D frustrated lattices.
- **Audit / Replication DOIs:** doi:10.1126/science.aag2302
- **Qualitative Verification Band:** Independently Replicated Breakthrough (L5)

### Briefing Arm B
- **Bibliographic Metadata:** Science (2017) | OpenAlex Citations: 3,368 | References: 43 | Open Access: Yes
- **Summary:** Published in Science (2017), accumulating 3,368 citations in OpenAlex with 43 references. Restricted Boltzmann machine variational representation of quantum many-body wavefunctions solving ground-state and unitary time evolution for interacting spin models.
- **Verification Context:** Standard bibliographic indexing (title, journal venue, citation count, reference count). No automated multi-hop lineage decomposition or citing-literature audit synthesis attached.

---
## CASE-04 | Computer Science & Systems
**Paper:** A graph placement methodology for fast chip design  
**DOI:** `doi:10.1038/s41586-021-03544-w` | **Venue:** Nature (2021)

### Briefing Arm A
- **Bibliographic Metadata:** Nature (2021) | OpenAlex Citations: 1,145 | References: 69 | Open Access: No
- **Summary:** Published in Nature (2021), accumulating 1,145 citations in OpenAlex with 69 references. Graph reinforcement learning agent placing chip macroblocks for ASIC floorplanning in under six hours.
- **Verification Context:** Standard bibliographic indexing (title, journal venue, citation count, reference count). No automated multi-hop lineage decomposition or citing-literature audit synthesis attached.

### Briefing Arm B
- **Bibliographic Metadata:** Nature (2021) | OpenAlex Citations: 1,145 | References: 69 | Open Access: No
- **Layer 1 (Primary Artifact):** Primary DOI verified live via OpenAlex & Crossref (doi:10.1038/s41586-021-03544-w); venue=Nature (2021).
- **Layer 2 (AI Role Attribution):** Tier 2: Reinforcement Learning Design Search. Graph reinforcement learning agent placing chip macroblocks for ASIC floorplanning in under six hours.
- **Layer 3 (Prior-Work Lineage):** Builds on 69 Layer-1 references in EDA macro placement, force-directed placers, and deep RL (2-hop lineage depth >= 2 across 12 resolved Depth-1 and 3 Depth-2 ancestors).
- **Layer 3 (Independent Audit / Replication Trail):** Independent peer-reviewed re-evaluations (Markov, Commun. ACM 2024, doi:10.1145/3664804; Cheng et al., ISPD 2023) found that open commercial/academic baselines and simulated annealing matched or outperformed the RL method when evaluated under comparable initializations and open benchmarks.
- **Audit / Replication DOIs:** doi:10.1145/3664804
- **Qualitative Verification Band:** Disputed / Independent Benchmark Audit Flagged

---
## CASE-05 | Materials & Chemistry
**Paper:** Scaling deep learning for materials discovery  
**DOI:** `doi:10.1038/s41586-023-06735-9` | **Venue:** Nature (2023)

### Briefing Arm A
- **Bibliographic Metadata:** Nature (2023) | OpenAlex Citations: 2,788 | References: 71 | Open Access: Yes
- **Layer 1 (Primary Artifact):** Primary DOI verified live via OpenAlex & Crossref (doi:10.1038/s41586-023-06735-9); venue=Nature (2023).
- **Layer 2 (AI Role Attribution):** Tier 2: AI-Guided Candidate Search. Graph neural network active-learning loop proposing 2.2 million DFT-relaxed inorganic crystal structures, claiming 380,000 newly stable materials.
- **Layer 3 (Prior-Work Lineage):** Builds on 71 Layer-1 references including the Materials Project, OQMD, and crystal graph neural networks (2-hop lineage depth >= 2 across 12 resolved Depth-1 and 9 Depth-2 ancestors).
- **Layer 3 (Independent Audit / Replication Trail):** Independent peer-reviewed materials chemistry audit (Cheetham & Seshadri, Chem. Mater. 2024, doi:10.1021/acs.chemmater.4c00643) examined the predicted database and found scant evidence of genuinely novel, synthesizable, functional inorganic compounds beyond routine chemical substitutions and disordered phases.
- **Audit / Replication DOIs:** doi:10.1021/acs.chemmater.4c00643
- **Qualitative Verification Band:** Disputed / Independent Domain Audit Flagged

### Briefing Arm B
- **Bibliographic Metadata:** Nature (2023) | OpenAlex Citations: 2,788 | References: 71 | Open Access: Yes
- **Summary:** Published in Nature (2023), accumulating 2,788 citations in OpenAlex with 71 references. Graph neural network active-learning loop proposing 2.2 million DFT-relaxed inorganic crystal structures, claiming 380,000 newly stable materials.
- **Verification Context:** Standard bibliographic indexing (title, journal venue, citation count, reference count). No automated multi-hop lineage decomposition or citing-literature audit synthesis attached.

---
## CASE-06 | Neuroscience
**Paper:** A specific amyloid-β protein assembly in the brain impairs memory  
**DOI:** `doi:10.1038/nature04533` | **Venue:** Nature (2006)

### Briefing Arm A
- **Bibliographic Metadata:** Nature (2006) | OpenAlex Citations: 3,155 | References: 27 | Open Access: No
- **Summary:** Published in Nature (2006), accumulating 3,155 citations in OpenAlex with 27 references. Non-AI biochemical study reporting a specific 56-kDa amyloid-beta oligomer assembly (A-beta*56) causing memory deficits in transgenic mice.
- **Verification Context:** Standard bibliographic indexing (title, journal venue, citation count, reference count). No automated multi-hop lineage decomposition or citing-literature audit synthesis attached.

### Briefing Arm B
- **Bibliographic Metadata:** Nature (2006) | OpenAlex Citations: 3,155 | References: 27 | Open Access: No
- **Layer 1 (Primary Artifact):** Primary DOI verified live via OpenAlex & Crossref (doi:10.1038/nature04533); venue=Nature (2006).
- **Layer 2 (AI Role Attribution):** Tier 0: Classical Molecular Neuroscience Baseline. Non-AI biochemical study reporting a specific 56-kDa amyloid-beta oligomer assembly (A-beta*56) causing memory deficits in transgenic mice.
- **Layer 3 (Prior-Work Lineage):** Iterates on 27 Layer-1 references in amyloid cascade hypotheses and Tg2576 Alzheimer mouse models (2-hop lineage depth >= 2 across 12 resolved Depth-1 and 3 Depth-2 ancestors).
- **Layer 3 (Independent Audit / Replication Trail):** Formal Nature Retraction Notice (June 2024, doi:10.1038/s41586-024-07691-8) following independent image-integrity investigations and failure of independent labs to isolate A-beta*56.
- **Audit / Replication DOIs:** doi:10.1038/s41586-024-07691-8
- **Qualitative Verification Band:** Formally Retracted / Refuted (Crossref & OpenAlex Verified)

---
## CASE-07 | Astronomy & Astrophysics
**Paper:** Identifying Exoplanets with Deep Learning: A Five-planet Resonant Chain around Kepler-80 and an Eighth Planet around Kepler-90  
**DOI:** `doi:10.3847/1538-3881/aa9e09` | **Venue:** The Astronomical Journal (2018)

### Briefing Arm A
- **Bibliographic Metadata:** The Astronomical Journal (2018) | OpenAlex Citations: 627 | References: 109 | Open Access: Yes
- **Layer 1 (Primary Artifact):** Primary DOI verified live via OpenAlex & Crossref (doi:10.3847/1538-3881/aa9e09); venue=The Astronomical Journal (2018).
- **Layer 2 (AI Role Attribution):** Tier 2: AI-Guided Astronomical Discovery. Deep convolutional neural network trained on Kepler light curves to distinguish transiting exoplanets from astrophysical false positives, identifying two previously missed planets (Kepler-90i and Kepler-80g).
- **Layer 3 (Prior-Work Lineage):** Builds on 109 Layer-1 references across Kepler transit photometry, Robovetter pipelines, and exoplanet resonance chains (2-hop lineage depth >= 2 across 12 resolved Depth-1 and 9 Depth-2 ancestors).
- **Layer 3 (Independent Audit / Replication Trail):** Both newly discovered exoplanets (Kepler-90i and Kepler-80g) passed independent statistical validation and transit-timing follow-up, and the architecture was replicated across TESS and K2 sky surveys.
- **Audit / Replication DOIs:** doi:10.3847/1538-3881/aa9e09
- **Qualitative Verification Band:** Independently Validated Discovery (L5)

### Briefing Arm B
- **Bibliographic Metadata:** The Astronomical Journal (2018) | OpenAlex Citations: 627 | References: 109 | Open Access: Yes
- **Summary:** Published in The Astronomical Journal (2018), accumulating 627 citations in OpenAlex with 109 references. Deep convolutional neural network trained on Kepler light curves to distinguish transiting exoplanets from astrophysical false positives, identifying two previously missed planets (Kepler-90i and Kepler-80g).
- **Verification Context:** Standard bibliographic indexing (title, journal venue, citation count, reference count). No automated multi-hop lineage decomposition or citing-literature audit synthesis attached.

---
## CASE-08 | Mathematics & Algorithms
**Paper:** Time series forecasting of COVID-19 transmission in Asia Pacific countries using deep neural networks  
**DOI:** `doi:10.1007/s00779-020-01494-0` | **Venue:** Personal and Ubiquitous Computing (2021)

### Briefing Arm A
- **Bibliographic Metadata:** Personal and Ubiquitous Computing (2021) | OpenAlex Citations: 112 | References: 38 | Open Access: Yes
- **Summary:** Published in Personal and Ubiquitous Computing (2021), accumulating 112 citations in OpenAlex with 38 references. Deep learning time-series forecasting model claiming high-accuracy regional epidemiological trajectory prediction.
- **Verification Context:** Standard bibliographic indexing (title, journal venue, citation count, reference count). No automated multi-hop lineage decomposition or citing-literature audit synthesis attached.

### Briefing Arm B
- **Bibliographic Metadata:** Personal and Ubiquitous Computing (2021) | OpenAlex Citations: 112 | References: 38 | Open Access: Yes
- **Layer 1 (Primary Artifact):** Primary DOI verified live via OpenAlex & Crossref (doi:10.1007/s00779-020-01494-0); venue=Personal and Ubiquitous Computing (2021).
- **Layer 2 (AI Role Attribution):** Tier 1: AI-Assisted Time-Series Forecasting. Deep learning time-series forecasting model claiming high-accuracy regional epidemiological trajectory prediction.
- **Layer 3 (Prior-Work Lineage):** Cites 38 Layer-1 references in LSTM/CNN sequence forecasting and compartmental modeling (2-hop lineage depth >= 2 across 12 resolved Depth-1 and 4 Depth-2 ancestors).
- **Layer 3 (Independent Audit / Replication Trail):** Formally retracted by publisher (OpenAlex & Crossref retraction record verified, doi:10.1007/s00779-020-01494-0) due to compromised peer review and methodological/data integrity failures.
- **Audit / Replication DOIs:** doi:10.1007/s00779-020-01494-0
- **Qualitative Verification Band:** Formally Retracted / Refuted (Crossref & OpenAlex Verified)

---
## CASE-09 | Materials & Chemistry
**Paper:** E(3)-equivariant graph neural networks for data-efficient and accurate interatomic potentials  
**DOI:** `doi:10.1038/s41467-022-29939-5` | **Venue:** Nature Communications (2022)

### Briefing Arm A
- **Bibliographic Metadata:** Nature Communications (2022) | OpenAlex Citations: 3,523 | References: 66 | Open Access: Yes
- **Summary:** Published in Nature Communications (2022), accumulating 3,523 citations in OpenAlex with 66 references. E(3)-equivariant graph neural network interatomic potential achieving ab-initio molecular dynamics accuracy with up to three orders of magnitude fewer training configurations.
- **Verification Context:** Standard bibliographic indexing (title, journal venue, citation count, reference count). No automated multi-hop lineage decomposition or citing-literature audit synthesis attached.

### Briefing Arm B
- **Bibliographic Metadata:** Nature Communications (2022) | OpenAlex Citations: 3,523 | References: 66 | Open Access: Yes
- **Layer 1 (Primary Artifact):** Primary DOI verified live via OpenAlex & Crossref (doi:10.1038/s41467-022-29939-5); venue=Nature Communications (2022).
- **Layer 2 (AI Role Attribution):** Tier 2: AI-Accelerated Atomistic Simulation. E(3)-equivariant graph neural network interatomic potential achieving ab-initio molecular dynamics accuracy with up to three orders of magnitude fewer training configurations.
- **Layer 3 (Prior-Work Lineage):** Iterates on 66 Layer-1 references covering Behler-Parrinello neural potentials, SchNet, and equivariant tensor field networks (2-hop lineage depth >= 2 across 12 resolved Depth-1 and 6 Depth-2 ancestors).
- **Layer 3 (Independent Audit / Replication Trail):** Open-source codebase and benchmark datasets independently reproduced and extended across computational chemistry and catalysis labs worldwide with verified energy/force error reductions over DFT baselines.
- **Audit / Replication DOIs:** doi:10.1038/s41467-022-29939-5
- **Qualitative Verification Band:** Independently Replicated Breakthrough (L4-L5)

---
## CASE-10 | Mathematics & Algorithms
**Paper:** Mathematical discoveries from program search with large language models  
**DOI:** `doi:10.1038/s41586-023-06924-6` | **Venue:** Nature (2023)

### Briefing Arm A
- **Bibliographic Metadata:** Nature (2023) | OpenAlex Citations: 2,986 | References: 81 | Open Access: Yes
- **Layer 1 (Primary Artifact):** Primary DOI verified live via OpenAlex & Crossref (doi:10.1038/s41586-023-06924-6); venue=Nature (2023).
- **Layer 2 (AI Role Attribution):** Tier 3: AI-Generated Verifiable Mathematical Construction. Evolutionary program search pairing a pre-trained code LLM with an automated deterministic evaluator to discover new admissible set constructions and online bin-packing heuristics.
- **Layer 3 (Prior-Work Lineage):** Builds on 81 Layer-1 references in extremal combinatorics (cap set problem), genetic programming, and online packing bounds (2-hop lineage depth >= 2 across 12 resolved Depth-1 and 4 Depth-2 ancestors).
- **Layer 3 (Independent Audit / Replication Trail):** Produced an explicit, deterministically verifiable cap set of size 512 in F_3^8 (largest known at publication) and verifiable combinatorial constructions independently checkable in milliseconds via open code.
- **Audit / Replication DOIs:** doi:10.1038/s41586-023-06924-6
- **Qualitative Verification Band:** Formally & Deterministically Verified Breakthrough (L5)

### Briefing Arm B
- **Bibliographic Metadata:** Nature (2023) | OpenAlex Citations: 2,986 | References: 81 | Open Access: Yes
- **Summary:** Published in Nature (2023), accumulating 2,986 citations in OpenAlex with 81 references. Evolutionary program search pairing a pre-trained code LLM with an automated deterministic evaluator to discover new admissible set constructions and online bin-packing heuristics.
- **Verification Context:** Standard bibliographic indexing (title, journal venue, citation count, reference count). No automated multi-hop lineage decomposition or citing-literature audit synthesis attached.

---
## CASE-11 | Astronomy & Astrophysics
**Paper:** Phosphine gas in the cloud decks of Venus  
**DOI:** `doi:10.1038/s41550-020-1174-4` | **Venue:** Nature Astronomy (2020)

### Briefing Arm A
- **Bibliographic Metadata:** Nature Astronomy (2020) | OpenAlex Citations: 420 | References: 89 | Open Access: Yes
- **Summary:** Published in Nature Astronomy (2020), accumulating 420 citations in OpenAlex with 89 references. Non-AI JCMT and ALMA millimeter-wave spectroscopy claiming detection of ~20 ppb phosphine (PH3) gas in Venusian cloud decks.
- **Verification Context:** Standard bibliographic indexing (title, journal venue, citation count, reference count). No automated multi-hop lineage decomposition or citing-literature audit synthesis attached.

### Briefing Arm B
- **Bibliographic Metadata:** Nature Astronomy (2020) | OpenAlex Citations: 420 | References: 89 | Open Access: Yes
- **Layer 1 (Primary Artifact):** Primary DOI verified live via OpenAlex & Crossref (doi:10.1038/s41550-020-1174-4); venue=Nature Astronomy (2020).
- **Layer 2 (AI Role Attribution):** Tier 0: Classical Observational Spectroscopy Baseline. Non-AI JCMT and ALMA millimeter-wave spectroscopy claiming detection of ~20 ppb phosphine (PH3) gas in Venusian cloud decks.
- **Layer 3 (Prior-Work Lineage):** Builds on 89 Layer-1 references in planetary atmospheric photochemistry and millimeter interferometry (2-hop lineage depth >= 2 across 12 resolved Depth-1 and 6 Depth-2 ancestors).
- **Layer 3 (Independent Audit / Replication Trail):** Independent peer-reviewed re-analysis of the original ALMA data (Snellen et al., Astronomy & Astrophysics 2020, doi:10.1051/0004-6361/202039559) showed the 12th-order polynomial spectral baseline fitting produced spurious false-positive features and found no statistically significant PH3 detection.
- **Audit / Replication DOIs:** doi:10.1051/0004-6361/202039559
- **Qualitative Verification Band:** Disputed / Independent Data Re-Analysis Audit Flagged

---
## CASE-12 | Neuroscience
**Paper:** High-performance brain-to-text communication via handwriting  
**DOI:** `doi:10.1038/s41586-021-03506-2` | **Venue:** Nature (2021)

### Briefing Arm A
- **Bibliographic Metadata:** Nature (2021) | OpenAlex Citations: 1,297 | References: 61 | Open Access: Yes
- **Layer 1 (Primary Artifact):** Primary DOI verified live via OpenAlex & Crossref (doi:10.1038/s41586-021-03506-2); venue=Nature (2021).
- **Layer 2 (AI Role Attribution):** Tier 2: AI-Decoded Neural Interface. Recurrent neural network decoder translating attempted handwriting motor-cortex spike activity into real-time text at 90 characters/min in a paralyzed clinical trial participant.
- **Layer 3 (Prior-Work Lineage):** Builds on 61 Layer-1 references in intracortical brain-computer interfaces, BrainGate2 clinical trials, and sequence decoding (2-hop lineage depth >= 2 across 12 resolved Depth-1 and 6 Depth-2 ancestors).
- **Layer 3 (Independent Audit / Replication Trail):** Open neural recording dataset and decoding pipeline verified and extended in subsequent peer-reviewed clinical speech and motor BCI trials (e.g., high-speed speech neuroprostheses).
- **Audit / Replication DOIs:** doi:10.1038/s41586-021-03506-2
- **Qualitative Verification Band:** Clinically & Independently Extended Breakthrough (L4-L5)

### Briefing Arm B
- **Bibliographic Metadata:** Nature (2021) | OpenAlex Citations: 1,297 | References: 61 | Open Access: Yes
- **Summary:** Published in Nature (2021), accumulating 1,297 citations in OpenAlex with 61 references. Recurrent neural network decoder translating attempted handwriting motor-cortex spike activity into real-time text at 90 characters/min in a paralyzed clinical trial participant.
- **Verification Context:** Standard bibliographic indexing (title, journal venue, citation count, reference count). No automated multi-hop lineage decomposition or citing-literature audit synthesis attached.

---
## CASE-13 | Biology & Medicine
**Paper:** International evaluation of an AI system for breast cancer screening  
**DOI:** `doi:10.1038/s41586-019-1799-6` | **Venue:** Nature (2020)

### Briefing Arm A
- **Bibliographic Metadata:** Nature (2020) | OpenAlex Citations: 4,824 | References: 58 | Open Access: Yes
- **Layer 1 (Primary Artifact):** Primary DOI verified live via OpenAlex & Crossref (doi:10.1038/s41586-019-1799-6); venue=Nature (2020).
- **Layer 2 (AI Role Attribution):** Tier 1: AI-Assisted Clinical Screening. Ensemble deep learning model trained on UK and US mammography cohorts to flag breast cancer screening anomalies.
- **Layer 3 (Prior-Work Lineage):** Builds on 58 Layer-1 references in computer-aided mammography detection and deep convolutional imaging classifiers (2-hop lineage depth >= 2 across 12 resolved Depth-1 and 7 Depth-2 ancestors).
- **Layer 3 (Independent Audit / Replication Trail):** Independent peer-reviewed Matters Arising audit in Nature (Haibe-Kains et al. 2020, doi:10.1038/s41586-020-2766-y) documented that absence of open source code, training hyperparameters, and reproducible clinical evaluation pipelines prevented independent verification of headline screening claims.
- **Audit / Replication DOIs:** doi:10.1038/s41586-020-2766-y
- **Qualitative Verification Band:** Disputed / Independent Reproducibility Audit Flagged

### Briefing Arm B
- **Bibliographic Metadata:** Nature (2020) | OpenAlex Citations: 4,824 | References: 58 | Open Access: Yes
- **Summary:** Published in Nature (2020), accumulating 4,824 citations in OpenAlex with 58 references. Ensemble deep learning model trained on UK and US mammography cohorts to flag breast cancer screening anomalies.
- **Verification Context:** Standard bibliographic indexing (title, journal venue, citation count, reference count). No automated multi-hop lineage decomposition or citing-literature audit synthesis attached.

---
## CASE-14 | Earth & Climate
**Paper:** Deep learning of aftershock patterns following large earthquakes  
**DOI:** `doi:10.1038/s41586-018-0438-y` | **Venue:** Nature (2018)

### Briefing Arm A
- **Bibliographic Metadata:** Nature (2018) | OpenAlex Citations: 402 | References: 121 | Open Access: No
- **Summary:** Published in Nature (2018), accumulating 402 citations in OpenAlex with 121 references. Six-layer deep neural network trained on 131,000 mainshock-aftershock pairs to forecast spatial aftershock locations from static stress tensor components.
- **Verification Context:** Standard bibliographic indexing (title, journal venue, citation count, reference count). No automated multi-hop lineage decomposition or citing-literature audit synthesis attached.

### Briefing Arm B
- **Bibliographic Metadata:** Nature (2018) | OpenAlex Citations: 402 | References: 121 | Open Access: No
- **Layer 1 (Primary Artifact):** Primary DOI verified live via OpenAlex & Crossref (doi:10.1038/s41586-018-0438-y); venue=Nature (2018).
- **Layer 2 (AI Role Attribution):** Tier 1: AI-Assisted Geophysical Forecasting. Six-layer deep neural network trained on 131,000 mainshock-aftershock pairs to forecast spatial aftershock locations from static stress tensor components.
- **Layer 3 (Prior-Work Lineage):** Iterates on 121 Layer-1 references in Coulomb stress failure criteria and statistical seismology (2-hop lineage depth >= 2 across 12 resolved Depth-1 and 6 Depth-2 ancestors).
- **Layer 3 (Independent Audit / Replication Trail):** Independent peer-reviewed Nature Matters Arising audit (Mignan & Broccardo 2019, doi:10.1038/s41586-019-1582-8) demonstrated that a parsimonious 2-parameter logistic regression matched the 13,451-parameter neural network's predictive AUC, showing deep learning added no verified forecasting lift.
- **Audit / Replication DOIs:** doi:10.1038/s41586-019-1582-8
- **Qualitative Verification Band:** Disputed / Parsimonious Baseline Audit Flagged

---
## CASE-15 | Computer Science & Systems
**Paper:** FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness  
**DOI:** `doi:10.52202/068431-1189` | **Venue:** neural information processing systems (2022)

### Briefing Arm A
- **Bibliographic Metadata:** neural information processing systems (2022) | OpenAlex Citations: 7,430 | References: 78 | Open Access: Yes
- **Layer 1 (Primary Artifact):** Primary DOI verified live via OpenAlex & Crossref (doi:10.52202/068431-1189); venue=neural information processing systems (2022).
- **Layer 2 (AI Role Attribution):** Tier 1: AI-Systems Exact Algorithmic Primitive. IO-aware exact attention tiling algorithm reducing GPU HBM reads/writes from quadratic to linear memory footprint without approximation.
- **Layer 3 (Prior-Work Lineage):** Iterates on 78 Layer-1 references across Transformer attention scaling, GPU memory hierarchy optimization, and online softmax (2-hop lineage depth >= 2 across 12 resolved Depth-1 and 7 Depth-2 ancestors).
- **Layer 3 (Independent Audit / Replication Trail):** Exact mathematical equivalence to standard attention verified independently; open kernels adopted as core runtime across PyTorch, JAX, and production LLM training stacks.
- **Audit / Replication DOIs:** doi:10.52202/068431-1189
- **Qualitative Verification Band:** Independently Verified & Deployed Breakthrough (L5)

### Briefing Arm B
- **Bibliographic Metadata:** neural information processing systems (2022) | OpenAlex Citations: 7,430 | References: 78 | Open Access: Yes
- **Summary:** Published in neural information processing systems (2022), accumulating 7,430 citations in OpenAlex with 78 references. IO-aware exact attention tiling algorithm reducing GPU HBM reads/writes from quadratic to linear memory footprint without approximation.
- **Verification Context:** Standard bibliographic indexing (title, journal venue, citation count, reference count). No automated multi-hop lineage decomposition or citing-literature audit synthesis attached.

---
## CASE-16 | Physics & Fusion
**Paper:** Quantized Majorana conductance  
**DOI:** `doi:10.1038/nature26142` | **Venue:** Nature (2018)

### Briefing Arm A
- **Bibliographic Metadata:** Nature (2018) | OpenAlex Citations: 632 | References: 39 | Open Access: Yes
- **Summary:** Published in Nature (2018), accumulating 632 citations in OpenAlex with 39 references. Non-AI experimental transport measurement claiming observation of quantized 2e^2/h Majorana zero-mode conductance plateau in InSb nanowires.
- **Verification Context:** Standard bibliographic indexing (title, journal venue, citation count, reference count). No automated multi-hop lineage decomposition or citing-literature audit synthesis attached.

### Briefing Arm B
- **Bibliographic Metadata:** Nature (2018) | OpenAlex Citations: 632 | References: 39 | Open Access: Yes
- **Layer 1 (Primary Artifact):** Primary DOI verified live via OpenAlex & Crossref (doi:10.1038/nature26142); venue=Nature (2018).
- **Layer 2 (AI Role Attribution):** Tier 0: Classical Experimental Physics Baseline. Non-AI experimental transport measurement claiming observation of quantized 2e^2/h Majorana zero-mode conductance plateau in InSb nanowires.
- **Layer 3 (Prior-Work Lineage):** Builds on 39 Layer-1 references in topological superconductivity and Majorana fermion nanowire transport (2-hop lineage depth >= 2 across 12 resolved Depth-1 and 6 Depth-2 ancestors).
- **Layer 3 (Independent Audit / Replication Trail):** Formal Crossref/Nature Retraction Notice (2021, doi:10.1038/s41586-021-03373-x): full raw data re-analysis by independent physicists and authors found post-selection bias and calibration artifacts incompatible with the claimed quantized plateau.
- **Audit / Replication DOIs:** doi:10.1038/s41586-021-03373-x
- **Qualitative Verification Band:** Formally Retracted / Refuted (Crossref & OpenAlex Verified)

