# MMS — Pillar I

**Verify the mathematics.**

A known solution is manufactured, its source terms are derived exactly, and the code must reproduce it at the expected order. ALADIN uses this alongside analytical benchmarks, independent oracles, convergence studies and negative controls (a test that must fail when a term is removed). **RES-02** is the example: ideal, resistive and Hall MHD with an exact solution crossing the axis in full 3D; its predecessor **MMS-01 failed** and found a real defect next to the axis (RESIDUAL v01 → v01.1). MMS verifies the implementation; it does not by itself show that the physical model describes nature.

## Evidence

- **RES-02**: ideal, resistive and Hall MHD with an exact solution crossing the axis in full 3D, 5/5 PASS · [RESIDUAL v01.1, 10.5281/zenodo.24498958](https://doi.org/10.5281/zenodo.24498958)
- **MMS-01 FAIL, kept**: found the axis defect in RESIDUAL v01 on its first run · same record
- Kernel verification reports with manufactured and analytical references: [`Kernels/`](../../Kernels/README.md)

---
[ALADIN OpenScience](../README.md) · [Back to the main README](../../README.md) · [Known limitations](../../LIMITATIONS.md)
