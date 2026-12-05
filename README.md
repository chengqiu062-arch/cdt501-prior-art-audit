# cdt501-prior-art-audit

Supporting material for the individual final paper:

**Unreported Pixels: A Rubric-Based Audit of Preservation and Change Records in Photo-Restoration Prior Art**
ZHOU Zijun (3230230), CDT501, Section 1 / Group 7, Lingnan University.

## Contents

| File | What it is |
| --- | --- |
| `coding_sheet.csv` | The coded corpus. One row per source (18 sources: 3 patents, 15 papers). Columns: `source_id, short_cite, stratum, year, P1_stated, P2_measured, P3_any_metric, R1_artefact, R2_tolerance, R3_code_released, evidence_note`. |
| `audit_stats.py` | Aggregation script. Validates the code domain, counts by stratum, computes Wilson score 95% intervals, writes `results_by_item.csv` and renders `figure1_reporting_rates.png`. |
| `results_by_item.csv` | Output of the script: counts, shares and interval bounds for each of the six items. |
| `figure1_reporting_rates.png` | Output of the script: Figure 1 of the paper. |

## Coding scheme

| Item | Question put to each source | Coded 1 only if |
| --- | --- | --- |
| P1 | Is it stated that pixels outside the edit region are unchanged? | An explicit sentence, caption or claim; inference from the architecture does not count. |
| P2 | Is that property measured? | A metric computed only outside the declared region, with a numeric tolerance. |
| P3 | Is any numeric fidelity metric reported? | PSNR, SSIM, LPIPS, FID, identity similarity, or detection precision/recall. |
| R1 | Is a per-pixel change artefact delivered? | A difference map, changed-pixel mask or flag list shipped with the output. |
| R2 | Is a tolerance for acceptable change defined? | A numeric threshold above which a change is flagged or rejected. |
| R3 | Are code or weights released? | A public repository with checkpoints. Not applicable to patents (`NA`). |

Ambiguity is coded 0. The decision rules were fixed before any source was coded.

## Reproduction

Requires Python 3 (developed on 3.15.0). Only the standard library is needed for the counts; `matplotlib` is needed for the figure, and is skipped with a message if absent.

```
python audit_stats.py
```

Place `audit_stats.py` and `coding_sheet.csv` in the same directory. The script reads the sheet from its own directory, writes the two output files there, and prints the counts to standard output. It has no network access and no random component, so the same sheet always yields the same table.

If `matplotlib` is missing:

```
pip install matplotlib
```

## Note on the corpus

The three patents were retained from the group's review of prior art (Group 7, 2026, §2); the fifteen papers were reached by forward and backward citation snowball from the group's five papers, in two rounds, the second of which added no eligible source. This is not a database search: no Scopus or Web of Science query was run and no screening flow is reported. The paper treats this as a limitation (Section 5.2), not a virtue.