# Aladin Z-Pinch Far-Wall Benchmark

A standalone Z-pinch benchmark from equilibrium to instability: the benchmark paper, its reference values, the fitting script and the linear-mode tables for m = 0 and m = 1. It is the shared test of the CMP-01, CMP-02 and CMP-03 comparisons.

## Archive and references

- v1.1 (with the CMP-03 results): [10.5281/zenodo.24906944](https://doi.org/10.5281/zenodo.24906944)
- v1.0: [10.5281/zenodo.24694247](https://doi.org/10.5281/zenodo.24694247)

## Files and fingerprints

Verify every file at once from inside this folder with `sha224sum -c FOLDER_SHA224SUMS.txt` (Linux) or `shasum -a 224 -c FOLDER_SHA224SUMS.txt` (macOS); each line must report `OK`. Fingerprints in the table are shown in groups of four characters for readability.

| File | Bytes | SHA-224 |
|---|---:|---|
| `Aladin_ZPinch_FarWall_Benchmark.pdf` | 289,237 | `9d21 0bdd df95 bfd7 0079 e7b9 0c34 98d4 890a 81d5 8f62 64a4 fb5f 47c7` |
| `CMP01_REFERENCES_v1.json` | 685 | `3f56 018e 91e0 cea4 a44f 7eab d8c2 b058 07b4 4212 e937 a660 446a a129` |
| `cmp01_fit.py` | 2,952 | `76d4 e65c 8e10 250b fa89 f6a4 4e5c c115 85a5 b017 34e2 ab42 4657 0470` |
| `farwall_mode_m0.tab` | 883,423 | `b070 8eee 798e 30cb 4692 4169 a4a4 f115 1c35 98ef ccb4 bcbe ed7b 0a07` |
| `farwall_mode_m1.tab` | 441,106 | `aef2 efb0 217f 84a9 7fce 36ca 785a fb80 ea61 e98d 24eb 8dbf 7075 132a` |

---
[Back to the main README](../README.md) · [Release Register](../RELEASES.md) · [Reproducing](../REPRODUCING.md)
