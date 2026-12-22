# Aladin Z-Pinch Far-Wall Benchmark

A standalone Z-pinch benchmark from equilibrium to instability: the benchmark paper, its reference values, the fitting script and the linear-mode tables for m = 0 and m = 1. It is the shared test of the CMP-01, CMP-02 and CMP-03 comparisons.

## Archive and references

- v1.1 (with the CMP-03 results): [10.5281/zenodo.24906944](https://doi.org/10.5281/zenodo.24906944)
- v1.0: [10.5281/zenodo.24694247](https://doi.org/10.5281/zenodo.24694247)

## Files and fingerprints

Verify every file at once from inside this folder with `sha256sum -c FOLDER_SHA256SUMS.txt` (Linux) or `shasum -a 256 -c FOLDER_SHA256SUMS.txt` (macOS); each line must report `OK`. Single files can be compared with the table.

| File | Bytes | SHA-256 |
|---|---:|---|
| `Aladin_ZPinch_FarWall_Benchmark.pdf` | 289,237 | `bc257b68241a059aa7401014780a5325f0652ecefda66649ae6ad5941a79184d` |
| `CMP01_REFERENCES_v1.json` | 685 | `08d5010e4b1b2f6cf90e8ec8f496f7185e8f95df1f3dca89390d384489bf0ce5` |
| `cmp01_fit.py` | 2,952 | `c2593e3ca72dca112b91b9efe604e67e16af41c7956767bc98a52c05f28de75c` |
| `farwall_mode_m0.tab` | 883,423 | `95f080ba8ef468633f73ff0cf1d374131d6fff31811b1865cd518dfb8aca7c17` |
| `farwall_mode_m1.tab` | 441,106 | `bd9ab8a1d92d83450e2b4ee032f14422de6cb5188f7070a5708e6017e8b57943` |

---
[Back to the main README](../README.md) · [Release Register](../RELEASES.md) · [Reproducing](../REPRODUCING.md)
