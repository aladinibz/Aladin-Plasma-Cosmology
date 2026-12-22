# ByteWise — Pillar II

**Protect the acceptance criteria.**

- Pass/fail thresholds are written down and frozen **before** a test runs; the test files are hashed (SHA-256), so any later change to a threshold, by anyone including the author, is detectable. Hashes do not prevent a change; they expose it.
- **GPU = CPU** means the SHA-256 hashes of the compared arrays are identical, **within each campaign's stated comparison scope** (which grids, fields and step counts were compared). That scope is recorded in each campaign's thresholds and report. It is not a claim that every run of every configuration is bit-identical across hardware.
- Anything seen before the freeze (a preview, a plumbing run) is disclosed in the campaign's header. After a run starts, only the harness may be fixed, never the thresholds, and every change is disclosed with its reason.
- Development experiments and formal campaigns are kept distinct. Example: the stable modes of **AXM-01/AXM-02** have frequency errors below 0.5 %, damping and mode contamination that pass, and bit-identical GPU = CPU — and still **FAIL**, because the frozen convergence order is not met. The FAIL stays; the cause is being investigated.

## Evidence

- Every campaign's thresholds are frozen and hashed before it runs; the verdicts stay as frozen, PASS or FAIL.
- **AXM-01/02 stable modes**: pass on accuracy, damping and GPU = CPU, and still **FAIL** on the frozen convergence order · [10.5281/zenodo.24563970](https://doi.org/10.5281/zenodo.24563970)
- Comparison protocols frozen and published before the first scored run of the other code: [CMP-01](https://doi.org/10.5281/zenodo.24678882) · [CMP-02](https://doi.org/10.5281/zenodo.24755474) · [CMP-03](https://doi.org/10.5281/zenodo.24848561)

---
[ALADIN OpenScience](../README.md) · [Back to the main README](../../README.md) · [Known limitations](../../LIMITATIONS.md)
