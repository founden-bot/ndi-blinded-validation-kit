# NewScience NDI v2.5.3 Portfolio Due-Diligence & Anti-Phantom Retraction Watch Sample Pack

**Publisher:** NewScience (`https://newscience.ac`) | Operated by O-mega Enterprise, Inc. (United States)  
**Engine Release:** NDI v2.5.3 (December 31, 2026) | **Corrected:** January 1, 2027 | **Open License:** CC BY 4.0 (zero private scoring weights disclosed)  
**Primary Interfaces:** Web UI (`https://newscience.ac/discoveries` -> Portfolio audit tab) | REST (`POST https://newscience.ac/api/v1/evaluate-portfolio`) | Python (`pip install -U newscience`, `v0.3.1`) | Official MCP (`ac.newscience/scientific-discovery-evaluator`)

---

## 1. Why Depth-1 Foundation Auditing Matters (and Why Naive Retraction Checkers Fail)

R&D scouting teams, pharma BD groups, and deep-tech venture investment committees routinely audit a candidate startup's flagship papers. Two opposite failure modes silently break naive bibliography checks:

1. **Silent Retracted / Expression-of-Concern (EoC) Foundation Contagion:** A newly posted paper or preclinical target study looks clean on the surface while directly relying on retracted or EoC-flagged Depth-1 foundation papers. Cross-checking outgoing Depth-1 reference edges against the **65,887 Crossref Retraction Watch DOIs** (`doi:10.13003/c23rw1d9`) shows which of them a paper cites.
2. **Phantom Retraction False Positives from Crossref Fuzzy Reference Matching:** During our 23,074-edge audit, NewScience uncovered a systematic upstream data trap: Crossref's `doi-asserted-by:crossref` fuzzy reference matcher intermittently mis-links clean references in landmark papers to unrelated retracted DOIs (for example, fuzzy-linking clean references in DeepMind's FunSearch and Tokamak papers to retracted Hindawi `10.1155/2021/6593438`). Our filter leaves those wrong links out.

> **Correction, 1 January 2027.** Until 1 January 2027 this page said the check raised no false alarms on 423 breakthrough papers (0 of 423) and caught 12 of 12 real cases. Please do not use those two figures: they were counted on the same papers the filter was built on. Ordinary papers do get flags. In our test of 1 January 2027, 24 of 1,000 random biomedical papers cited work that was already retracted or under an expression of concern, and none of those 1,000 papers had been retracted. A flag is a reason to look closer, never a finding that a paper is wrong. Current results: https://newscience.ac/validation

---

## 2. Reproducible 4-Paper Sample Portfolio (`sample_portfolio.bib`)

Use [`sample_portfolio.bib`](./sample_portfolio.bib) directly in the web UI, Python SDK, REST API, or MCP server to verify clean landmarks alongside high-citation disputed physical-science and preprint-recovery benchmarks:

| Identifier | Role in Sample Portfolio | Expected Signal |
|---|---|---|
| `10.1038/s41586-021-03819-2` | AlphaFold2 (*Nature*, 2021) | High-confidence verified AI biology landmark (`0` phantom retractions) |
| `10.1038/nature25792` | EDGES 21-cm (*Nature*, 2018) | Mature unretracted disputed claim; OpenCitations surfaces Hills 2018 (*Nature*) and SARAS-3 2022 (*Nature Astronomy*) |
| `2612.46947` | Peer-accepted *Phys. Rev. D* preprint | Published-DOI bridge recovers `10.1103/97vm-tftt` (`65` Crossref references) without Day-0 collapse |
| `2612.24539` | Withdrawn 2026 arXiv preprint | Caught at NDI `1.0` even where upstream citation indexes still list it active |

---

## 3. Run Locally in 10 Seconds (Zero Auth Required for Up to 5 Papers)

### Python SDK (`newscience >= 0.3.0`)
```bash
pip install --upgrade newscience
newscience portfolio --bibtex sample_portfolio.bib --name "Sample Diligence Screen" --format markdown
```

```python
import newscience

with open("sample_portfolio.bib", encoding="utf-8") as f:
    report = newscience.evaluate_portfolio(
        text=f.read(),
        portfolio_name="Sample Diligence Screen",
    )

print("Integrity Grade:", report["summary"]["integrity_grade"])
print("Critical Risk Papers:", report["summary"]["critical_risk_count"])
```

### REST API (`curl`)
```bash
curl -s -X POST "https://newscience.ac/api/v1/evaluate-portfolio" \
  -H "Content-Type: application/json" \
  -d '{
    "portfolio_name": "Sample Diligence Screen",
    "identifiers": [
      "10.1038/s41586-021-03819-2",
      "10.1038/nature25792",
      "2612.46947",
      "2612.24539"
    ],
    "format": "json"
  }'
```

### Streamable HTTP MCP (`evaluate_portfolio`)
Connect any MCP-compatible client (Claude, Cursor, Codex, enterprise research agents) to `https://newscience.ac/api/mcp/scientific-discovery` or `https://newscience.ac/api/mcp` and invoke `evaluate_portfolio` with `identifiers` or `text` (BibTeX).

---

## 4. Commercial Scale & IP Boundary
- **Free Self-Serve Tier:** Up to 5 papers per portfolio batch via web UI, REST, Python SDK, or MCP (zero sign-up).
- **Pro & Institutional Plans:** Up to 25 papers per portfolio batch, higher rate limits, IC-ready Markdown/CSV/JSON exports, and full 360-discovery 5-layer registry access at `https://newscience.ac/pricing?utm_source=github&utm_medium=repo&utm_campaign=ndi_v253_portfolio_pack` or via **AWS Marketplace** (`https://aws.amazon.com/marketplace/pp/prodview-rtsgilmsydihm`).
- **IP Boundary:** Proprietary server-side scoring weights, calibration constants, and internal model parameters remain protected intellectual property of O-mega Enterprise, Inc. and are not disclosed in this pack.
