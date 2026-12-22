# Bundle — Pillar V

**Preserve and distribute the evidence.**

Each test runs inside a bundle manager that seals the configuration, raw measurements, log and verdict with SHA-256 checksums. Each release ships its code, campaigns, bundles and report, archived on Zenodo with a DOI, so any number in this README can be traced to the files that produced it — independently of the Colab session or GPU that made them.

## Evidence

- Every release is archived on Zenodo with its SHA-256-sealed evidence: see the [Release Register](../../RELEASES.md).
- Example in this repository: [`AladinDriver/v4.0.2/`](../../AladinDriver/README.md): code, report, CPU and GPU evidence, `SHA256SUMS.txt`, `MANIFEST_v4.0.2.sha256`
- Every folder of this repository carries a machine-checkable fingerprint list (`FOLDER_SHA*SUMS.txt`).

---
[ALADIN OpenScience](../README.md) · [Back to the main README](../../README.md) · [Known limitations](../../LIMITATIONS.md)
