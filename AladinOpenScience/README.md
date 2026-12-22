# ALADIN OpenScience — Establishing Trustworthy Computational Evidence

The methodology every ALADIN result is produced under: eight pillars, one for each way a computational experiment can go wrong. **ALADIN OpenScience** is being prepared as a standalone release (ALADIN OpenScience v1.0); the ALADIN Driver is its first full case study.

> **Never ask the scientific community to believe a result that you could instead give them the means to verify.**

## The evidence chain

**MMS** checks the mathematics → **ByteWise** freezes the criteria before the run → **REC** carries the run through interruptions → **ByByte** reproduces it bit for bit → **MakeReport** documents everything, failures included → **Bundle** seals the evidence with SHA-256 → **ORACLE** qualifies the references and instruments that judged it → **ProofTrail** links every conclusion back to the evidence it rests on.

## The eight pillars and their evidence

| # | Pillar | Question it answers | Example in the record |
|:--:|---|---|---|
| I | [**MMS**](01_MMS/README.md) | Are we solving the equations correctly? | MMS-01 **FAIL** found a real axis defect (RESIDUAL v01); RES-02 certified the fix · [10.5281/zenodo.24498958](https://doi.org/10.5281/zenodo.24498958) |
| II | [**ByteWise**](02_ByteWise/README.md) | Are the results judged by criteria frozen before the run? | AXM-01/02 stable modes stay **FAIL** on their frozen convergence order · [10.5281/zenodo.24563970](https://doi.org/10.5281/zenodo.24563970) |
| III | [**ByByte**](03_ByByte/README.md) | Does the experiment give the same answer again, to the last bit? | GPU = CPU bit-identical within each campaign's stated scope; LAYER3-01's arithmetic-environment amendment · [10.5281/zenodo.24983386](https://doi.org/10.5281/zenodo.24983386) |
| IV | [**MakeReport**](04_MakeReport/README.md) | Can another researcher see exactly what happened? | Every campaign report, with failures documented like successes |
| V | [**Bundle**](05_Bundle/README.md) | Does the evidence survive without the original machine? | Every release on Zenodo with its SHA-256-sealed evidence · [Release Register](../RELEASES.md) |
| VI | [**REC**](06_REC/README.md) | Can an interrupted run continue without changing its result? | REC-01: resumed runs follow uninterrupted ones to the last bit, 15/15 PASS · [10.5281/zenodo.24563970](https://doi.org/10.5281/zenodo.24563970) |
| VII | [**ORACLE**](07_ORACLE/README.md) | Can the judges of a result be trusted themselves? | ORACLE v1.1 and campaign 01, certification withheld · [10.5281/zenodo.24978825](https://doi.org/10.5281/zenodo.24978825) · [`07_ORACLE/`](07_ORACLE/README.md) |
| VIII | [**ProofTrail**](08_ProofTrail/README.md) | Can every conclusion be followed back to its exact evidence? | PTQ-01 qualification, 166/166 PASS within its frozen scope · [10.5281/zenodo.25293947](https://doi.org/10.5281/zenodo.25293947) · [`08_ProofTrail/`](08_ProofTrail/README.md) |

The full description of each pillar is in the main [README](../README.md#aladin-openscience--establishing-trustworthy-computational-evidence). The comparison campaigns CMP-01…03 ran under the first six pillars; ORACLE and ProofTrail were added after them.

## What these pillars are, and are not

The individual practices are established methods. ALADIN's contribution is to integrate them into one explicit methodology built into the instrument, rather than added after the experiment. They are internal ALADIN standards, not external certifications, and they do not replace independent replication, peer review or physical validation: they make those easier and more meaningful. Limits and open items are listed in [Known limitations](../LIMITATIONS.md).

---
[Back to the main README](../README.md) · [Release Register](../RELEASES.md) · [Reproducing](../REPRODUCING.md)
