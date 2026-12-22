# Known Limitations and Open Items

What failed, what is limited, and what is not yet established. Every item here is taken from the published reports and the main [README](README.md); each FAIL keeps its original verdict. Results elsewhere in this repository apply only to the tested configurations and frozen criteria.

## Status of the review

- **Not peer reviewed.** The Driver, its kernels and its campaigns are archived on Zenodo with their evidence. An archival DOI is not peer review or independent certification.
- **Lab review is AI-assisted.** Designs and results are reviewed by AI reviewers (ChatGPT, SuperGrok, Perplexity) under the Founder's authority, as described in [The ALADIN Lab](README.md#the-aladin-lab). This is not independent human verification.
- **No independent outside reproduction yet.** Reproduction by others is welcome: see [REPRODUCING.md](REPRODUCING.md).

## Driver (Gen I, v4.0.2)

| Item | Verdict | What is open |
|---|---|---|
| Stable azimuthal modes $m = 2, 3, 4$ (AXM-01/02) | **FAIL** on convergence order | A frequency bias of +0.251 % ($m=3$) and +0.282 % ($m=4$), flat under refinement; $m=2$ at +0.412 %, order 1.34 below the frozen 1.5. The mechanism is not yet established; the limiter's role is under study in Gen II (AXIS-02, development diagnostics, not a certified campaign) |
| DRV-05 part A: resistive decay D03, Alfvén wave D06 | **FAIL** on order (1.794, 1.614) | D06 diagnosed as time and space errors cancelling under the axis time step; D03 open. A finer refinement is proposed, not completed |
| DRV-01 D13, Hall heating | **FAIL**, test later found ill-posed | Kept with the explanation |
| Axis current, $m = 1$ and the innermost ring | PLUTO leads in CMP-02 (16–12) | AXIS-BR-01, a documented target for v5.0 |
| Growth-rate accuracy at coarse grids | Athena++ and PLUTO lead at $h \ge 1/32$ | The reason Gen II begins with reconstruction (LIM-01) |
| Lundquist field J × B | MPI-AMRVAC leads at every level and region in CMP-03 | Open |
| LUND-01 | PASS for equilibrium preservation | Perturbations of the Lundquist field are not tested |

## Kernels

- **UCT-CURL v1.3** is not a mimetic operator: div J ≠ 0 at truncation level, and grid-scale checkerboard modes of B are invisible to it. Later versions corrected the near-axis reconstruction (v1.5) and the axis current of odd modes (v1.6); full coupled qualification remains incomplete.
- **RESIDUAL v01** had an axis error found by manufactured solutions (MMS-01 FAIL, kept); fixed in v01.1 (RES-02).
- **G2** is a read-only diagnostic. An independent study found no additional predictive power in the regimes tested.
- **GYRO**: coupling of anisotropic stresses into the evolution is a separate, future milestone.
- Each kernel DOI is a citable research release, not a claim of completed end-to-end Driver qualification.

## Comparison campaigns

- **CMP-03:** a strict ByteWise verification **FAIL** is kept: the recomputed Part A fits agree with the stored ones to 1.74e-15 in the growth rate, but not bit for bit. MPI-AMRVAC's $m=1$ runs carry a native boundary limitation (amendment A17), reported per run without a verdict.
- **CMP-02:** without well-balancing, PLUTO's best scheme drifts less than ALADIN's base scheme. PLUTO's P8 scheme failed through the axis in qualification (diagnosed and published).
- **All three:** results hold for the tested configurations; finer grids and other configurations of the comparison codes are untested and open.

## Gen II (in development)

- Nothing from the Gen II accuracy research (LIM-01 Layers 1–4) is integrated into the Driver yet. Released research results, such as LAYER3-01, are standalone until integration is measured and qualified.
- FAILs kept in the development campaigns: SCALAR-01 (round-off bound violation at the exact CFL ceiling; unflagged non-finite outputs under stress inputs), SCALAR-02 (accuracy gate A1), SCALAR-03 (accuracy gate G6 in configuration A), STATIC-01 v1.0 and v1.1.
- The names *ACMR* and *Aladin Axis Anchor* are candidate names; originality claims wait for the literature check.

## Repository

- Some folders hold only a placeholder file (`.gitkeep` or a few characters) for programmes that are planned: `Birkeland/`, `GalacticDisk/`, `Gravity/`, `JxB/`, `Kink/`, `Sausage/`, and `Z-pinch/zpinch.py`, `Kernels/GLM/glm.py`, `Kernels/HLLD/hlld.py`, `Kernels/Residual/residual.py`, `Kernels/Aladin_Limiter/cc.py`, `cmp02/cac.py`. They contain no code or results.
- Two historical checksum lists name files that are not in this repository: `AladinDriver/v4.0.2/SHA256SUMS.txt` (`ALADIN_Driver_v4.0.2_cpu_states.tar`, `AXIS02_d3g3_gpu_results.tar.gz`) and `Kernels/Curl/SHA256SUMS.txt` (`ALADIN_UCT_CURL_v16_Report.pdf`, `ZENODO_text.txt`). The missing files are not in this repository; look for them in the corresponding Zenodo records. The lists are kept exactly as published. `MANIFEST_v4.0.2.sha256` describes the contents of the code archive and checks only after unpacking it.

## Scientific scope

The Driver and its benchmarks are tested against exact solutions and independent references. Cosmological ideas are hypotheses under test, claimed only through predictions written down before the experiment.

---
[Back to the main README](README.md) · [Release Register](RELEASES.md) · [Reproducing](REPRODUCING.md)
