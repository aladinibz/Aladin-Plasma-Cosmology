# Gen II — ALADIN Driver v5.0 (in development)

**ALADIN Driver v5.0 — Second-Generation Computational Plasma Research Driver**, for classical Z-pinch work. Built on the released Driver v4.0.2 ([10.5281/zenodo.24654690](https://doi.org/10.5281/zenodo.24654690)).

**Status: in development.** The v5.0 code will be published here at the release, with its report and evidence bundle on Zenodo. Until then, this folder records the plan and what has already been released along the way.

## Components, in the order of the work

| Step | Component | Status |
|---|---|---|
| 1 | **Open Science pillars in the Driver** (MMS, ByteWise, ByByte, MakeReport, Bundle, REC, ORACLE, ProofTrail) | Closed. Released along the way: The Aladin Certified Pressure Sign v1.0, [10.5281/zenodo.25336824](https://doi.org/10.5281/zenodo.25336824) |
| 2 | **UnitsManager and ReportManager** | Closed |
| 3 | **Aladin Field Registry (FR-01)** and the reconstruction limiter slot | In progress |
| — | **Accuracy into the limiter slot (ACC-01):** LIM-01 Layers 1–4 (ACMR-4, Aladin θ-Pair, positivity through time integration, MHD admissibility), measured before and after | Next. Layer 3 released: [10.5281/zenodo.24983386](https://doi.org/10.5281/zenodo.24983386) |
| — | **Aladin Diagnostics Registry and DiagnosticsManager (DR-01)**, then **Aladin Physical Diagnostics (DR-02):** energy, rotation, torque and transport budgets, helicity, force-free residual | In progress |
| 4 | **GYRO coupling:** diagnostic-only first, then anisotropic-pressure feedback | Planned |
| 5 | **ExperimentManager and ScienceManager** | Planned |
| 6 | **Adaptive Intelligence Layer (AIL)** | Planned |
| 7 | **Performance:** CUDA Graphs, warp-level kernels, warm start | Planned |
| — | **Aladin Linear Stability Engine:** linear growth-rate predictions compared with the Driver's nonlinear runs | Planned |
| 8 | **Comparative qualification round 2**, including MRI at 256 grid, then the v5.0 release | Planned |

Every component is developed under the same rules as Gen I: frozen criteria, every FAIL kept, evidence bundles published.

---
[Back to the main README](../README.md) · [Release Register](../RELEASES.md) · [Reproducing](../REPRODUCING.md)
