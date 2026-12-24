<div align="center">

# ALADIN Plasma Cosmology

**Native cylindrical MHD for Z-pinch and J × B plasma dynamics, from the laboratory to astrophysical scales**

[![DOI: Driver v4.0.2](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24654690-1F5FAD.svg)](https://doi.org/10.5281/zenodo.24654690)
[![DOI: ProofTrail v1.0](https://img.shields.io/badge/ProofTrail%20v1.0-10.5281%2Fzenodo.25560350-0A7E8C.svg)](https://doi.org/10.5281/zenodo.25560350)
[![Ledger: master fingerprint](https://img.shields.io/badge/Ledger-SHA--256%20d1e18e50%E2%80%A6e5e2-C9A227.svg)](https://doi.org/10.5281/zenodo.25560350)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![CUDA / CuPy](https://img.shields.io/badge/CUDA-CuPy%20RawKernel-76B900.svg)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0006--4457--557X-A6CE39.svg)](https://orcid.org/0009-0006-4457-557X)
[![Website](https://img.shields.io/badge/Website-aladinplasmacosmology.com-1F5FAD.svg)](https://www.aladinplasmacosmology.com)
[![X](https://img.shields.io/badge/X-%40AladinPlasma-000000.svg)](https://x.com/AladinPlasma)
[![Command Center](https://img.shields.io/badge/Command%20Center-Hugging%20Face-blueviolet.svg)](https://huggingface.co/spaces/aladinibz/PlasmaCosmology)

[![MMS](https://img.shields.io/badge/MMS-mathematical%20verification-0A7E8C.svg)](#1-mms--verify-the-mathematics)
[![ByteWise](https://img.shields.io/badge/ByteWise-frozen%20criteria-0A7E8C.svg)](#2-bytewise--protect-the-acceptance-criteria)
[![ByByte](https://img.shields.io/badge/ByByte-GPU%20%3D%20CPU%20bit--identical-0A7E8C.svg)](#3-bybyte--reproduce-the-numbers-bit-for-bit)
[![MakeReport](https://img.shields.io/badge/MakeReport-evidence%20transparency-0A7E8C.svg)](#4-makereport--document-the-complete-experiment)
[![Bundle](https://img.shields.io/badge/Bundle-SHA--256%20evidence-0A7E8C.svg)](#5-bundle--preserve-and-distribute-the-evidence)
[![REC](https://img.shields.io/badge/REC-deterministic%20recovery-0A7E8C.svg)](#6-rec--protect-the-interrupted-experiment)
[![ORACLE](https://img.shields.io/badge/ORACLE-verify%20the%20verifiers-0A7E8C.svg)](#7-oracle--verify-the-verifiers)
[![ProofTrail](https://img.shields.io/badge/ProofTrail-traceability-0A7E8C.svg)](#8-prooftrail--trace-every-conclusion-to-its-evidence)

**433 KB of computational source code, 865 KB including test campaigns, and 76,647 archived research files behind them — every one fingerprinted and verified: the [100 % ProofTrail](https://doi.org/10.5281/zenodo.25560350).**
Master fingerprint (SHA-256): `d1e1 8e50 3528 15d7 c478 e70d 3a25 5981 0fb4 53ba ee02 79fb ec56 36ac 3ebf e5e2`

**[www.aladinplasmacosmology.com](https://www.aladinplasmacosmology.com)** — the project's home: physics, technology, open science, cosmology, news, the ALADIN Plasma Cosmology Journal and official downloads

[Overview](#overview) · [Z-pinch](#the-z-pinch) · [Z-pinch benchmark](#native-cylindrical-z-pinch--benchmark-status) · [Far-Wall benchmark](#aladin-z-pinch-far-wall-benchmark--from-equilibrium-to-instability) · [J × B](#the-j--b-force) · [History](#historical-foundations) · [Driver](#aladin-native-cylindrical-mhd-driver) · [Comparisons](#comparative-verification--head-to-head-against-established-mhd-codes) · [Gen II](#gen-ii--accuracy-and-admissibility-in-development) · [Results](#quantitative-results) · [Kernels](#the-eleven-kernels--purpose-and-archival-references) · [Verification](#verification) · [OpenScience](#aladin-openscience--establishing-trustworthy-computational-evidence) · [Roadmap](#roadmap) · [Programs](#research-programs) · [Lab](#the-aladin-lab) · [Release Register](RELEASES.md) · [Reproducing](REPRODUCING.md) · [Cite](#citation)

</div>

---

## ALADIN at a glance

**ALADIN** is a research platform for magnetized plasma dynamics in **native cylindrical geometry**: a GPU-accelerated MHD Driver built from eleven kernels, each verified in its own campaign, its benchmarks, its head-to-head comparisons with established codes, and the Open Science infrastructure that makes every result checkable.

**[Download the frozen Gen I release](https://doi.org/10.5281/zenodo.24654690) · [Explore the kernels](Kernels/README.md) · [Reproduce a result](REPRODUCING.md) · [Release Register](RELEASES.md)**

| Scientific computing | Research verification | Open Science infrastructure |
|---|---|---|
| Native cylindrical finite volumes through the axis, staggered magnetic fields with upwind constrained transport, GPU = CPU bit-reproducible kernels | Exact and manufactured solutions, independent eigenmode references, convergence studies, pre-registered comparisons with Athena++, PLUTO and MPI-AMRVAC | Frozen acceptance criteria, bitwise comparisons, evidence bundles, checkpoint recovery, ORACLE and ProofTrail; every FAIL kept |

### Software generations

| Generation | Status | Use it for |
|---|---|---|
| **Gen I — Driver v4.0.2** | Released and frozen · [10.5281/zenodo.24654690](https://doi.org/10.5281/zenodo.24654690) | Published benchmarks, controlled experiments, comparison evidence |
| **Gen II — Driver v5.0** | In development · [plan and status](GenII_Driver_v5.0/README.md) | Higher-order reconstruction with admissibility, field and diagnostics registries, sealed runs |
| **Gen III — Driver v6.0** | Planned · [scope](GenIII_Driver_v6.0/README.md) | Plasma–vacuum interfaces and relativistic physics |

Development results are not release-level claims until they are released.

### Headline results

| Result | Measured | Scope and evidence |
|---|---|---|
| **Equilibrium preservation** (well-balanced residual) | Z-pinch drift ≈ 2e-17 to t = 15: **12.5–13.9 orders of magnitude** below PLUTO's best scheme | CMP-02, [10.5281/zenodo.24837689](https://doi.org/10.5281/zenodo.24837689) |
| **Current density through the axis** | **84 of 84** decisive headline rows against MPI-AMRVAC; axis-ring current error 1.46e-3 vs 9.18 for $m=2$ at h = 1/128 | CMP-03, [10.5281/zenodo.24906543](https://doi.org/10.5281/zenodo.24906543) |
| **Kink and sausage growth rates** | More accurate in **all 12** head-to-head rows against MPI-AMRVAC (finest kink +0.115 % vs −1.298 %) | CMP-03, same record |
| **Bessel J₀ Lundquist field through the axis** | Current order **2.000** (axis 2.00); equilibrium held with GPU = CPU | LUND-01, [10.5281/zenodo.24566722](https://doi.org/10.5281/zenodo.24566722) |
| **GPU = CPU bit-identical** | Identical bytes on GPU and CPU in all four DRV-05 parts, and for checkpoint recovery (REC-01), start-up (EGLM-02) and evidence modes (OSM-00) in v4.0.2 | The tests named; other tests and hardware state their own scope · [10.5281/zenodo.24654690](https://doi.org/10.5281/zenodo.24654690) |
| **FAIL kept: stable modes $m=2,3,4$** | Damping ≤ 1.2 % of ω and frequency within 0.22–0.43 %, but **FAIL on convergence order**: a frequency bias of +0.251 % ($m=3$) and +0.282 % ($m=4$), flat under refinement | AXM-01/02, [10.5281/zenodo.24563970](https://doi.org/10.5281/zenodo.24563970); under study in Gen II |
| **FAIL kept: DRV-05 part A** | Resistive decay D03 and Alfvén wave D06 **FAIL on order** (1.794 and 1.614); D06 diagnosed as time and space errors cancelling under the axis time step, D03 open | DRV-05, see [Quantitative results](#drv-05--the-non-axisymmetric-driver-tests-on-residual-v011-2425-november-2026) |
| **Where the comparison codes lead** | PLUTO and Athena++ on growth-rate accuracy at coarse grids and on parts of the axis current; MPI-AMRVAC on the Lundquist-field J × B | Stated in each report; the reason Gen II begins with reconstruction |

Results apply to the tested configurations and frozen criteria. Untested regimes are open. **Every FAIL, limitation and open item is listed in [Known limitations](LIMITATIONS.md).**

### Research entry points

| If you are interested in… | Start here |
|---|---|
| Z-pinch equilibrium and current-driven instabilities | [Aladin Z-Pinch Far-Wall Benchmark](https://doi.org/10.5281/zenodo.24906944) |
| Force-free fields and the native cylindrical axis | [LUND-01](https://doi.org/10.5281/zenodo.24566722) |
| Numerical methods and kernel design | [Kernel registry](Kernels/README.md) |
| Benchmarking against established codes | [Athena++](https://doi.org/10.5281/zenodo.24741238) · [PLUTO](https://doi.org/10.5281/zenodo.24837689) · [MPI-AMRVAC](https://doi.org/10.5281/zenodo.24906543) |
| Verification methodology and traceability | [ALADIN OpenScience](AladinOpenScience/README.md) · [ORACLE](https://doi.org/10.5281/zenodo.24978825) · [ProofTrail](AladinOpenScience/08_ProofTrail/README.md) |
| The numerical method (cylindrical finite volumes, UCT, HLLD, the axis) | [Numerical architecture](#numerical-architecture) · [Kernel registry](Kernels/README.md) |
| What failed, and what is not yet established | [Known limitations](LIMITATIONS.md) |
| Reproducing a result yourself | [Reproduction guide](REPRODUCING.md) · [Release Register](RELEASES.md) |
| Citing a version | [Cite](#citation) · [`CITATION.cff`](CITATION.cff) · [Release Register](RELEASES.md) |

*Known failures, limitations and correction histories are part of the scientific record. Astrophysical hypotheses remain hypotheses until tested.*

---

## Overview

Almost all visible matter in the universe is plasma: an electrically conducting medium that carries currents and responds to magnetic fields. In plasma, electromagnetic forces do not just act on matter; they **organise** it. Currents and magnetic fields can shape plasma into columns, filaments and flux ropes, and those structures appear across an enormous range of scales, from laboratory discharges to the solar corona, planetary magnetospheres and the interstellar medium.

**Plasma is often called the fourth state of matter**, alongside solids, liquids and gases. Unlike an ordinary neutral gas, plasma contains freely moving charged particles—electrons and ions—which respond collectively to electric and magnetic fields. These interactions allow plasma to support electric currents, electromagnetic waves, instabilities and complex structures that cannot be described by ordinary gas dynamics alone.

What makes plasma particularly fascinating is its **collective behaviour**. Charged particles generate electromagnetic fields, and those fields influence the motion of other particles. This continuous interaction creates a feedback system between matter, electric currents and magnetic fields. Under suitable conditions, plasma can develop organised structures, transport energy, accelerate particles, reconnect magnetic field lines and undergo powerful instabilities.

Plasma is not confined to distant astrophysical environments. It appears in **lightning, auroras, fluorescent lamps, fusion experiments and industrial discharges**. Beyond Earth, it dominates the observable material of the Sun and other stars, fills much of interplanetary and interstellar space, and plays a central role in the dynamics of galaxies and their surrounding environments.

Despite this abundance, plasma is not a single simple substance. Its behaviour depends on density, temperature, ionisation, magnetic-field strength, collisions and characteristic length and time scales. Some plasmas are well described by **magnetohydrodynamics (MHD)**, where the medium is treated as a conducting fluid. Others require kinetic descriptions that follow the motion and interactions of individual particle populations.

**One of the central questions of plasma physics is how electric currents and magnetic fields generate, maintain and destabilise organised structures.**

This question leads directly to two foundations of ALADIN Plasma Cosmology: the **Z-pinch**, where an electric current produces a magnetic field capable of compressing plasma, and the **Lorentz force, J × B**, which describes the electromagnetic force density acting on a current-carrying medium.

From these established physical principles, ALADIN develops numerical experiments to investigate plasma equilibrium, current-driven instabilities, magnetic evolution and the possible roles of plasma dynamics in astrophysical systems.

**ALADIN** studies this organising role of electromagnetism. Its core is two closely linked pieces of physics:

- **The Z-pinch**: the basic configuration in which an axial current confines its own plasma.
- **The J × B force**: the Lorentz force through which currents and magnetic fields self-organise plasma into coherent structures.

To investigate them, the project develops the **ALADIN Driver**: a GPU-accelerated MHD solver in native cylindrical coordinates $(r,\phi,z)$, built from **eleven computational kernels**. Its purpose is to test plasma-cosmology ideas through controlled numerical experiments on pinches, instabilities, field-aligned currents and magnetized astrophysical environments.

---

## The Z-pinch

An axial current $J_z$ generates an azimuthal magnetic field $B_\phi$, and the interaction between the two compresses the plasma toward the axis:

$$
\mathbf B = B_\phi(r)\,\hat{\boldsymbol\phi}, \qquad \mathbf J = J_z(r)\,\hat{\mathbf z}.
$$

The Z-pinch is one of the oldest and most fundamental configurations in plasma physics. It is the reference system for:

- **radial force balance** between magnetic compression and plasma pressure,
- **equilibrium** of current-carrying columns,
- **instabilities** that reshape them: the $m=0$ **sausage** mode and the $m=1$ **kink** mode,
- the behaviour of cylindrical geometry near the **axis** and the **outer boundary**.

It also serves as ALADIN's primary numerical benchmark.

## Native cylindrical Z-pinch — benchmark status

**Z-PINCH BENCHMARK · INDIVIDUAL PASS · 2,000-STEP EQUILIBRIUM TEST**

Analytical equilibrium and reported Driver time-evolution tests.

The normalized Z-pinch provides a common reference for the cylindrical magnetic field, discrete current reconstruction, radial Lorentz force, pressure balance and stationary evolution. For $\mu_0=1$:

$$
B_\phi(r)=\frac r2,\qquad J_z=1,\qquad f_r=-\frac r2,\qquad
P(r)=P_0-\frac{r^2}{4},\qquad \nabla\cdot\mathbf B=0.
$$

| Tested property | Analytical reference | Reported benchmark outcome |
|---|---|---|
| Axial current | $J_z=(1/r)\,d(rB_\phi)/dr=1$ | Reconstructed near floating-point precision |
| Radial magnetic force | $(\mathbf J\times\mathbf B)_r=-r/2$ | Reconstructed near floating-point precision |
| Magnetostatic pressure balance | $dP/dr=-r/2$ | Analytical equilibrium used as the reference state |
| Magnetic divergence | $\nabla\cdot\mathbf B=0$ | Divergence-free analytical reference |
| Stationary Driver evolution | Equilibrium preserved in time | Reported preservation over **2,000 time steps** |

This benchmark links the geometric and electromagnetic operators to an integrated equilibrium-preservation test. It is complemented by the separately reported $m=0$ sausage and $m=1$ kink growth-rate benchmarks, which test perturbations of the current-carrying plasma. The Z-pinch equilibrium result is specific to the stated setup and does not imply stability against all perturbations.

### Aladin Z-Pinch Far-Wall Benchmark — from equilibrium to instability

**ZPINCH-FW-01 · CODE-INDEPENDENT · RACED AGAINST ATHENA++, PLUTO AND MPI-AMRVAC**

The Z-pinch benchmark evolved into a fully specified, code-independent test of the two classic pinch instabilities. A current-carrying pinch (radius $a=1$, current confined to $r<1$, $J_z=(1-r^2)^2$) sits inside a **rigid, perfectly conducting wall at $r=3$**, far from the plasma, with a current-free exterior $B_\phi=1/(6r)$ and $\beta_a=1$. Every code runs it in its own native cylindrical geometry, through its own axis treatment, and must reproduce the linear growth of:

| Mode | Reference growth rate $g_\text{ref}$ | Reference uncertainty |
|---|---:|---:|
| Kink, $m=1$, $k=2\pi$ | **0.37633792230674074** | $1.06\times10^{-8}$ |
| Sausage, $m=0$, $k=2\pi$ | **0.19045576553497445** | $4.59\times10^{-8}$ |

The references come from an independent finite-difference eigenvalue oracle with Richardson extrapolation, cross-checked for the kink by a Chebyshev solver to $3.9\times10^{-9}$, four to six orders of magnitude below the code errors measured so far. Scoring is frozen and shared by every code: a projected-amplitude growth fit on three grids ($h=1/8, 1/16, 1/32$), with quality gates for linearity, clean exponential growth, mode purity and time-step uncertainty.

It is Part A of all three comparison campaigns (CMP-01, CMP-02, CMP-03; see [Comparisons](#comparative-verification--head-to-head-against-established-mhd-codes)). Paper, eigenmode tables, shared fit script and references: [`Aladin_Far-Wall_Zpinch_Benchmark/`](Aladin_Far-Wall_Zpinch_Benchmark/) · [v1.1 (rename edition + CMP-03 results), 10.5281/zenodo.24906944](https://doi.org/10.5281/zenodo.24906944) · [v1.0, 10.5281/zenodo.24694247](https://doi.org/10.5281/zenodo.24694247)



### Bessel $J_0$ — Lundquist force-free field through the axis

**LUND-01 · PASS · ALL THREE PARTS · GPU = CPU**

The second analytical equilibrium is the Lundquist field: a **force-free** pinch, where the current flows along the field, so $\mathbf J\times\mathbf B=0$ everywhere. The plain Z-pinch is held by pressure against an inward $\mathbf J\times\mathbf B$ force. This field instead has zero net magnetic force density. Both fields cross the axis, so together they test the Driver's axis treatment in two opposite force regimes.

With $\mu_0=1$:

$$
B_z(r)=J_0(kr),\qquad B_\phi(r)=J_1(kr),\qquad \nabla\times\mathbf B=k\,\mathbf B,\qquad \mathbf J\times\mathbf B=0 .
$$

| Tested property | Analytical reference | Measured result |
|---|---|---|
| Current through the axis | $\mathbf J=k\mathbf B$ | Convergence order **2.000** (axis ring **2.00**) |
| Ideal-MHD equilibrium | Field stays at rest | Drift **1.5e-4** after 10 Alfvén times, order **2.83** |
| Hall-MHD equilibrium | Field stays at rest | Drift **4.7e-5**, order **2.59** |
| Reproducibility | Bit-identical | GPU = CPU |

The initial condition is written as exact face averages of $J_0$ and $J_1$. Scope: LUND-01 tests **equilibrium preservation**, not stability. Perturbations of the Lundquist field have not been tested. The Z-pinch's $m=0$ and $m=1$ instabilities are measured separately as growth rates. · [AXIS-01, 10.5281/zenodo.24563970](https://doi.org/10.5281/zenodo.24563970) · [LUND-01 Bessel J₀ record, 10.5281/zenodo.24566722](https://doi.org/10.5281/zenodo.24566722)

---

## The J × B force

The force density on a current-carrying plasma is the Lorentz force

$$
\boxed{\;\mathbf f_L = \mathbf J \times \mathbf B\;}, \qquad \mathbf J = \frac{1}{\mu_0}\,\nabla\times\mathbf B .
$$

**The J × B force is a central mechanism in magnetized-plasma dynamics.** It concentrates currents into filaments, holds pinches together, twists flux ropes, and drives the structures that emerge in magnetized plasma. In the Z-pinch it takes its simplest form:

$$
J_z = \frac{1}{\mu_0\, r}\frac{d}{dr}\bigl(r B_\phi\bigr), \qquad f_r = -J_z B_\phi ,
$$

an inward radial force. In a static equilibrium it is balanced by the pressure gradient, $dP/dr = f_r$.

In MHD, reconstructing current from the magnetic field requires an accurate discrete curl $\nabla\times\mathbf B$. This is particularly important near the cylindrical axis, where geometric consistency affects the Lorentz force and Hall terms.

### Reference benchmark

The normalised analytical Z-pinch ($\mu_0 = 1$):

$$
B_\phi = \tfrac12 r \quad\Longrightarrow\quad J_z = 1, \qquad f_r = -\tfrac12 r, \qquad \nabla\cdot\mathbf B = 0, \qquad P(r) = P_0 - \tfrac14 r^2 .
$$

| Observable | Analytical value | Tests |
|---|---|---|
| Azimuthal field | $B_\phi = 0.5\,r$ | cylindrical field representation |
| Axial current | $J_z = 1$ | discrete curl |
| Radial Lorentz force | $f_r = -0.5\,r$ | J × B reconstruction |
| Divergence | $\nabla\cdot\mathbf B = 0$ | magnetic constraint |
| Pressure balance | $dP/dr = -0.5\,r$ | force equilibrium |

---

## Historical foundations

*From the first experiments with electric currents to modern plasma laboratories and space missions.*

ALADIN builds on more than two centuries of work on currents, magnetic forces and pinches.

**The J × B force**

| Year | Scientist / program | Contribution |
|---|---|---|
| 1820–1826 | **André-Marie Ampère** | Forces between electric currents; the foundation of electrodynamics |
| 1820 | **Jean-Baptiste Biot & Félix Savart** | The magnetic field produced by a current |
| 1865 | **James Clerk Maxwell** | Unified equations of electricity and magnetism |
| 1889 | **Oliver Heaviside** | The magnetic force on a moving charge |
| 1892–1895 | **Hendrik Lorentz** | The complete force law $\mathbf F = q(\mathbf E + \mathbf v\times\mathbf B)$, whose continuum form is $\mathbf J\times\mathbf B$ |

**The pinch**

| Year | Scientist / program | Contribution |
|---|---|---|
| 1790 | **Martinus van Marum** | High-current discharges through wires: the first observed pinch effects |
| 1905 | **J. A. Pollock & S. Barraclough** | Explained a lightning-crushed copper tube as magnetic compression by the current: the first explained Z-pinch |
| 1934 | **Willard H. Bennett** | The Bennett relation: equilibrium of a self-confined current-carrying plasma |
| 1937 | **Lewi Tonks** | Named the "pinch effect" |
| 1954 | **Martin Kruskal & Martin Schwarzschild** | Theory of pinch instabilities, including the kink and sausage modes |
| 1950s | **ZETA, Perhapsatron and Kurchatov programs** | Z-pinches as the first large fusion experiments |

**Plasma in space**

| Year | Scientist / program | Contribution |
|---|---|---|
| 1942–1970s | **Hannes Alfvén** | Founder of magnetohydrodynamics (Nobel Prize in Physics, 1970); argued that currents and magnetic forces shape cosmic plasma |
| 1986 | **Anthony Peratt** | Simulations of interacting current filaments forming galaxy-like structures |

**Plasma laboratories today**

The same physics is studied experimentally every day. A few facilities closest to ALADIN's focus:

| Facility | Location | Relevance |
|---|---|---|
| **Z Machine** — Sandia National Laboratories | New Mexico, USA | The world's most powerful pulsed-power Z-pinch, driving currents of tens of megaamperes |
| **MAGPIE** — Imperial College London | London, UK | Pulsed-power laboratory astrophysics: Z-pinch-driven jets, shocks and magnetized flows |
| **Zap Energy** | Washington, USA | Sheared-flow-stabilised Z-pinch, aiming at fusion with a pinch that resists its instabilities |
| **Bellan Plasma Lab** — Caltech | California, USA | Laboratory flux ropes and jets that mimic solar and astrophysical structures |
| **MRX** — Princeton Plasma Physics Laboratory | New Jersey, USA | Magnetic reconnection, the process that releases magnetic energy in plasma |
| **LAPD** — Basic Plasma Science Facility, UCLA | California, USA | Large-scale plasma device for Alfvén waves and current-carrying plasma |
| **Wendelstein 7-X** — Max Planck IPP | Greifswald, Germany | Stellarator for long-duration magnetic confinement |
| **ITER** | Cadarache, France | International tokamak, the largest magnetic-confinement fusion experiment under construction |

And in space, missions such as **NASA's Magnetospheric Multiscale (MMS)** and the **Parker Solar Probe** measure currents, fields and reconnection directly in natural plasma.

---

## ALADIN Native-Cylindrical MHD Driver

**Current release: v4.0.2 (29 November 2026) · Native cylindrical geometry · 11 CUDA kernel slots** · [10.5281/zenodo.24654690](https://doi.org/10.5281/zenodo.24654690)

**Generation I (v4.0.2) is the frozen reference.** It is the version raced against Athena++, PLUTO and MPI-AMRVAC (below), and it is not modified. Work on **Generation II (v5.0, "Second-Generation Computational Plasma Research Driver")** has started with reconstruction accuracy and admissibility; see [Gen II](#gen-ii--accuracy-and-admissibility-in-development).

v4.0.2 adds certified checkpoint recovery (REC-01), a bit-reproducible start-up (EGLM-02) and the OpenScienceManager evidence modes FULL / LIGHT / OFF (OSM-00), each GPU = CPU bit-identical. The release report states the open items as results for the regime tested: the stable-mode frequency bias and the DRV-05 A order FAILs. AXIS-02 diagnostics trace the bias to the MC slope limiter, because without a limiter the scheme converges at order 1.77–1.87, and the Alfvén test D06 converges at order 1.939. Reconstruction research continues as LIM-01.

The Driver is a modular MHD solver written in **Python and CUDA** (CuPy `RawKernel`) for NVIDIA GPUs. It coordinates geometry, state, boundary conditions, time integration and diagnostics, and delegates each physical operation to a dedicated kernel.

**Design**

- **Native cylindrical coordinates.** Metric factors, radial face areas and cylindrical cell volumes are part of every operator:
  $$\Delta V = \frac{r_{i+1/2}^2 - r_{i-1/2}^2}{2}\,\Delta\phi\,\Delta z .$$
- **Staggered magnetic fields.** Face-centred $\mathbf B$ and edge-centred EMFs, in a constrained-transport layout.
- **GPU execution.** Each heavy operation is its own CUDA kernel, run on L4- and A100-class hardware.
- **Diagnostics.** Current density, Lorentz force, magnetic and kinetic energy, $\nabla\cdot\mathbf B$, conservation and residuals.
- **Modularity.** Every kernel can be tested in isolation before it is coupled into the full solver.

**Version:** v4.0.2 (Gen I, released and frozen) · **Platform:** Python, CUDA and CuPy `RawKernel` · **Hardware:** NVIDIA T4, L4 and A100 · **Stage:** Gen I verified and compared against three established codes; Gen II in development.

### Numerical architecture

The solver advances conserved MHD variables on a cylindrical finite-volume grid. Magnetic fields are represented on staggered faces, while edge-centred electromotive forces support constrained-transport updates. Radial, azimuthal and axial flux operators are handled separately, with geometric source terms and axis-specific reconstruction included in the cylindrical discretization.

The modular execution path combines primitive-variable recovery, directional MHD fluxes, conserved-state residuals, non-ideal electromotive forces, magnetic-field updates and divergence control. The framework also provides diagnostics for current density, Lorentz force, magnetic energy, conservation and numerical residuals.

**Selected solver benchmarks**

| Benchmark | Reported result | Qualification |
|---|---|---|
| **Z-pinch equilibrium** | Analytical current and Lorentz-force reconstruction near floating-point precision; reported 2,000-step equilibrium preservation | **Individual benchmark PASS** |
| **Sausage instability (m = 0)** | Linear growth-rate error **0.8289%** against an independent linear eigen-solver (finite differences), confirmed to 7 digits by a second, spectral oracle | Individual benchmark PASS |
| **Kink instability (m = 1)** | Finest-grid linear growth-rate error **0.7337%**; refinement order **2.967**; GPU = CPU bit-identical | **PASS** (K01 run 3, all five criteria); run 2 FAIL on CPU/GPU equality kept in the record |
| **Hall-MHD wave (DRV-03)** | Both polarities at $32\times64\times128$: error **0.047%** (order **2.05**) and **0.081%** (order **1.96**); endurance runs of **245,016** and **454,761** steps on an A100 with **zero recovery events** and div B at round-off | **PASS** (DRV-03 parts B and C) |
| **Resistive magnetic decay (D03)** | **0.18014%** relative error at **32 × 64 × 128** after **53,122 steps**; reported CPU/GPU difference **0** | Accuracy and compared-output reproducibility PASS; **full DRV-04R Part A FAIL** because order **1.794 < 1.8** |
| **Manufactured solutions through the axis (MMS-01, RES-02)** | Ideal, resistive and Hall MHD with an exact solution crossing the axis in full 3D: L1 order **≥ 1.855** for all 8 variables from $32\times64\times64$ to $64\times128\times128$ ($v_r$ **2.00**); negative control detects a missing term; GPU = CPU bit-identical | **PASS** (RES-02, 5/5) with RESIDUAL v01.1; MMS-01 **FAIL** on v01 ($v_r$ order 1.65) kept — it found the axis defect |
| **Non-axisymmetric re-run on RESIDUAL v01.1 (DRV-05)** | Kink m = 1: **0.690%**, order **3.03**; Hall waves: **0.0814%** (order **1.957**, 454,759 steps on an L4) and **0.0466%** (order **2.048**); resistive decay D03 **0.180%** (order 1.794) and Alfvén D06 **0.0111%** (order 1.614) | Parts K, B, C **PASS**; part A **FAIL** on order (D03, D06), kept, and diagnosed (D06: time and space errors cancelling under the axis CFL); GPU = CPU bit-identical in all four parts |
| **Current at the axis for every azimuthal mode (AXJ-01, CURL-08)** | Exact Bessel fields $A_z=J_m(kr)\cos m\phi$, $m=0\ldots4$, and $B_\phi=J_1(kr)\to J_z=kJ_0(kr)$: axis-ring order **3.00** for the kink mode $m=1$ (was **1.02** in v1.5), **2.99** for $m=3$; every even mode second order | **PASS** with UCT-CURL v1.6 (CURL-08, 11/11, GPU = CPU); the v1.5 **FAIL** that found the defect is kept |
| **Lundquist force-free field through the axis (LUND-01)** | $B_z=J_0(kr)$, $B_\phi=J_1(kr)$, $\mathbf J=k\mathbf B$: current order **2.000** (axis **2.00**); ideal equilibrium drift **1.5e-4** after 10 Alfvén times (order **2.83**); Hall equilibrium drift **4.7e-5** (order **2.59**) | **PASS**, all three parts, GPU = CPU · [AXIS-01, 10.5281/zenodo.24563970](https://doi.org/10.5281/zenodo.24563970) · [LUND-01, 10.5281/zenodo.24566722](https://doi.org/10.5281/zenodo.24566722) |
| **Azimuthal modes m = 0…4 through the axis (AXM-01, AXM-02)** | Growing modes: sausage $m=0$ **2.1%** (order **2.30**), kink $m=1$ at $k=4\pi$ **4.0%** (order **2.86**). Stable modes $m=2,3,4$: damping ≤ **1.2%** of ω, mode contamination ≤ **0.06%**, frequency within **0.22–0.43%** | Growing modes **PASS**; stable modes **FAIL** on convergence order. Measured cleanly by full-state modal projection (AXM-02), the frequency carries a bias of **+0.251%** ($m=3$) and **+0.282%** ($m=4$) that is flat under refinement (observed order 0.14 and 0.33); $m=2$ is at **+0.412%** and still falling (order 1.34, below the frozen 1.5). Two independent oracles agree to 8 digits, so the evidence points toward the Driver's discretisation (the mechanism is not yet established). AXIS-02 (in progress, development diagnostics, not yet a certified campaign): the tested ring-0 and time-step variations did not explain the observed frequency bias; the discrete linearised operator without a limiter converges toward the oracle (+6.00% → +2.61% → +0.76% at $n_r$ = 12/24/48, order rising to 1.77) and matches time evolution within 0.03 points; the limiter's role is under study · [AXIS-01, 10.5281/zenodo.24563970](https://doi.org/10.5281/zenodo.24563970) |

---

## Comparative verification — head-to-head against established MHD codes

*Pre-registered comparisons: each protocol is frozen and published on Zenodo before the first scored run of the other code; every result — win, loss, tie or failure — is published with its evidence bundle. Tallies count scored comparison rows (one run is measured several ways); there is no overall winner.*

| Campaign | Opponent | Protocol (frozen first) | Results |
|---|---|---|---|
| **CMP-01** | Athena++ (Cartesian) | [10.5281/zenodo.24678882](https://doi.org/10.5281/zenodo.24678882) · [10.5281/zenodo.24726095](https://doi.org/10.5281/zenodo.24726095) | [10.5281/zenodo.24741238](https://doi.org/10.5281/zenodo.24741238) |
| **CMP-02** | PLUTO 4.4-patch4 (native cylindrical) | [10.5281/zenodo.24755474](https://doi.org/10.5281/zenodo.24755474) | [10.5281/zenodo.24837689](https://doi.org/10.5281/zenodo.24837689) |
| **CMP-03** | MPI-AMRVAC v3.2 (native cylindrical, CT) | [10.5281/zenodo.24848561](https://doi.org/10.5281/zenodo.24848561) · [10.5281/zenodo.24864223](https://doi.org/10.5281/zenodo.24864223) · A17 [10.5281/zenodo.24874426](https://doi.org/10.5281/zenodo.24874426) | [10.5281/zenodo.24906543](https://doi.org/10.5281/zenodo.24906543) (final, Parts A + B) · Part B: [10.5281/zenodo.24871967](https://doi.org/10.5281/zenodo.24871967) |

**The comparison round is complete.** All three campaigns race ALADIN v4.0.2 ([10.5281/zenodo.24654690](https://doi.org/10.5281/zenodo.24654690)) on the **Aladin Z-Pinch Far-Wall Benchmark** (ZPINCH-FW-01; v1.1 with the CMP-03 results: [10.5281/zenodo.24906944](https://doi.org/10.5281/zenodo.24906944); v1.0: [10.5281/zenodo.24694247](https://doi.org/10.5281/zenodo.24694247)):
- **Part A:** linear kink and sausage growth.
- **Part B:** native-cylindrical electromagnetic operators (current $\mathbf J=\nabla\times\mathbf B$, Lorentz force $\mathbf J\times\mathbf B$, Bessel modes $m=1\ldots4$ through the axis) and equilibrium preservation.

CMP-02 and CMP-03 reuse ALADIN's CMP-01 evidence (not re-run). Each opponent races in its strongest configuration, selected by a pre-registered qualification: eight schemes for PLUTO; for MPI-AMRVAC, rules frozen in [10.5281/zenodo.24848561](https://doi.org/10.5281/zenodo.24848561) and the selection in [10.5281/zenodo.24857449](https://doi.org/10.5281/zenodo.24857449).

### CMP-03 — ALADIN v4.0.2 vs MPI-AMRVAC v3.2 (5–6 December 2026)

Both codes run native cylindrical with constrained transport. MPI-AMRVAC is unmodified (commit c45d846), in its qualified configuration A1 at CFL 0.8 with its "pole" axis boundary.

| Where ALADIN leads | |
|---|---|
| **Growth rates (Part A)** | The more accurate kink and sausage growth rate in **all 12 head-to-head rows** (h = 1/8…1/32, best and baseline pairings). Finest grid: kink **+0.115 % vs −1.298 %**, sausage **−0.994 % vs −5.659 %** |
| **Clean instability growth** | Sausage end purity **0.999 vs 0.290** at h = 1/32. MPI-AMRVAC's sausage is flagged "clean linear growth not established" at every level. ALADIN's own flags are kept in the report |
| **Current density J (Part B)** | **84 of 84** decisive headline rows (vector L1, 8 fields × 4 levels × 3 regions). The largest gap is on the axis ring of the higher Bessel modes: at h = 1/128 the axis-ring current error is **1.46e-3 vs 9.18** for $m=2$ (MPI-AMRVAC's axis-ring order 0.00) and **3.59e-4 vs 0.621** for $m=3$ |
| **Lorentz force J × B** | 20–24 of 32 rows per region (MPI-AMRVAC: 4 per region) |
| **Equilibrium preservation** | The well-balanced option holds both equilibria at round-off by construction |

| Where MPI-AMRVAC leads | |
|---|---|
| **Lundquist field J × B** | More accurate on the force-free Lundquist field at **every level and in every region**: its one consistent win at t = 0 |
| **Individual current rows** | 18 individual-component or L2 / L∞ current rows |
| **Without well-balancing** | The equilibrium comparison is split: ALADIN better in drift, $B_z$, pressure, density and energy change; MPI-AMRVAC better in the maximum residual, the maximum velocity (or tied) and $B_\phi$ next to the axis |

Execution: Part A 20 / 20 production runs; Part B 32 + 7 runs and 3,988 scored rows (21 unscored by the frozen sampling-degenerate rule).

What stays in the record:
- **A strict ByteWise verification FAIL.** The recomputed Part A fits agree with the stored ones to $1.74\times10^{-15}$ in the growth rate, but not bit for bit.
- **MPI-AMRVAC's $m=1$ runs carry a native boundary limitation (A17),** with wall $B_r$ up to $3.7\times10^{-8}$ of the field scale. It is reported per run, with no verdict.
- **Scope.** These are results for the tested configurations. Finer grids and other MPI-AMRVAC configurations are untested and open.

### CMP-02 — ALADIN v4.0.2 vs PLUTO 4.4 (4 December 2026)

| Where ALADIN leads | |
|---|---|
| **Equilibrium preservation** | Well-balanced RESIDUAL formulation: Z-pinch drift ≈ 2e-17 to t = 15 — **12.5–13.9 orders of magnitude** less than PLUTO's best scheme; Lundquist field **7.7–10.8 orders** closer. Scored rows **116–0** (Z-pinch), **158–24** (Lundquist) |
| **Lorentz force J × B** | **64–24** — global 18–8, near the axis 24–8, innermost axis ring 22–8 |
| **Field B and higher modes** | Field B **20–0** near the axis, **10–0** globally; $m=2\ldots4$ current 3.0–4.5× more accurate across the domain, up to **≈ 2,650×** in the innermost ring |
| **Clean instability growth** | Sausage eigenmode purity **99.9 % vs 77.0 %**; amplitude linearity **6/6 vs 0/6**; finest kink growth-rate error 0.115 % vs 0.380 % |

| Where PLUTO leads | |
|---|---|
| Growth-rate accuracy | Best configurations at $h \ge 1/32$: **5 of 6** rows (finest sausage +0.072 % vs −0.994 %), with the higher observed sausage convergence order |
| Axis current | The $m=1$ current and the innermost-ring current (16–12) — ALADIN's documented AXIS-BR-01 target for v5.0 |
| Without well-balancing | PLUTO's best scheme drifts less than ALADIN's base scheme |

Execution: 54 PLUTO evolution runs + 32 field evaluations, 377,375 PLUTO time steps, ≈ 46 h on a Colab L4 across 3 sessions and 2 interruptions — 8 runs resumed from verified checkpoints, **0 runs lost**. PLUTO's P8 scheme failed through the axis in qualification (diagnosed and published). Report v1.0.9 with the full correction history (v1.0 → v1.0.9).

### CMP-01 — ALADIN v4.0.2 vs Athena++

ALADIN leads in equilibrium preservation (**12.6–14.0** and **8.4–11.4 orders of magnitude** less drift), native-cylindrical current (**29–0** across the domain), J × B (25 of 29 headline rows) and clean sausage growth (purity 0.999 vs 0.813); Athena++ leads in growth-rate accuracy at $h \ge 1/32$ and in the innermost axis ring. Full report and evidence: [10.5281/zenodo.24741238](https://doi.org/10.5281/zenodo.24741238).

---

## Gen II — accuracy and admissibility (in development)

*Where the comparisons showed ALADIN losing, Gen II starts.*

**Why reconstruction first.**
- Athena++ and PLUTO led on growth-rate accuracy at coarse grids, and on parts of the axis current.
- AXIS-02 traced the stable-mode frequency bias to the MC slope limiter.
- So Gen II begins with the reconstruction itself (LIM-01): higher accuracy together with admissibility.

**The Gen II engineering standard (Aladin Admissibility Standard, AAS-01).** Every kernel output is either admissible or explicitly refused or flagged.

**Status.**
- These are development campaigns on CPU reference implementations, in FP64 with exact-rational oracles. Every design and code file is frozen by SHA-256 before its run.
- Gen I (v4.0.2) and the opponent codes are not touched.
- Nothing here is integrated into the Driver yet. The results will be published on Zenodo with their evidence bundles.

| Campaign | What it tests | Result (every FAIL kept) |
|---|---|---|
| **SCALAR-01** | The θ-limiter on the cylindrical parabola reconstruction, in time evolution | θ1 variant: **0 theorem violations** over 18 million eligible cells; conservation ≤ 4e-14. **FAIL kept:** the SH variant violates the bound by round-off (≤ 1.7e-18) at the exact CFL ceiling, and the stress inputs produced 3 unflagged non-finite outputs per configuration |
| **SCALAR-02** | **ACMR-4** (quartic cylindrical moment reconstruction) with **θ1-cert**, an exact-rational certificate oracle | Every certification item **PASS**: 21.6 million cells, 0 theorem-contradicting cells, 14.46 million re-checked independently. **Campaign FAIL** on accuracy gate A1 alone |
| **SCALAR-03** | **Aladin θ-Pair**: independent left/right face limiting, interior positivity by an exact Bernstein certificate | **22 verdict items PASS**: 20.0 million cells theorem-level, 4.37 million sampled and 220,400 re-checked with 0 failures, orders up to 4.93. **Accuracy against the moment parabola (SCALAR-01):** L1 error **8.95e-8 vs 2.01e-5**, about **225× smaller**, at configuration A′ (sin⁴ advection, N = 512); the same comparison gives about **50×** in A and **32×** in B (a cross-campaign comparison: same test and grid, different campaigns). **FAIL on the accuracy gate G6 in configuration A only**, pre-registered in the frozen design (L1 ratio up to 1.164 against 1.05). Configurations A′ and B pass |
| **STATIC-01** | Static accuracy of ACMR-4 against high-precision references (80–160 digits, Taylor and Gauss–Legendre oracles) | v1.0 **FAIL** (round-off-sensitive criteria) and v1.1 **FAIL** (a precision leak in the reference code), both kept. **v1.2 PASS 15/15**: worst order **4.96** on the development set and **4.98** on a fresh holdout (design order 5) |
| **LAYER3-01** | Positivity through the time integrator (SSP-RK3): a predictive certificate for every cell and every Runge–Kutta stage, audited against an exact IEEE-754 binary64 oracle | **PASS 11/11** (v1.0.1, MIT): [10.5281/zenodo.24983386](https://doi.org/10.5281/zenodo.24983386). A new version adds the Founder's own reproduction in the frozen environment: [10.5281/zenodo.24983748](https://doi.org/10.5281/zenodo.24983748) |

**A reproducibility lesson from LAYER3-01.**
- Its preflight refused to start on a second machine: two reference jobs differed in the last bits.
- The cause, isolated by a controlled experiment, was NumPy choosing different machine code for `exp` and `pow` on CPUs with and without AVX-512.
- The fix is an environment amendment (v1.0.1) that applies only to the campaign's own processes. No numerical code changed, and no threshold moved.
- With it, two different CPUs (Intel and AMD) reproduce the reference jobs bit for bit.

### Driver v5.0 architecture — every field named, every run sealed (in development)

Alongside the reconstruction work, Gen II rebuilds what surrounds the numerics, so that a v5.0 result carries its own proof of what was run. In development, CPU reference first; nothing below is released yet, and each part will be published on Zenodo with its evidence bundle and its failures.

- **Aladin Field Registry (FR-01).** Every array the Driver holds is declared by name, with its shape, units and meaning. An independent checker walks the running Driver against the registry before a sealed run starts: a field that is missing, undeclared, of the wrong shape, or sharing memory with another refuses the run before its first step.
- **Named checkpoints.** A checkpoint stores the 16 state fields by their registry names, with a manifest of their SHA-256 fingerprints, the run's configuration, its equilibrium and the identity of the exact code that produced it. A restart is accepted only into a new Driver, from the run's own last checkpoint, and only if every field matches its record.
- **Execution identity.** The Driver freezes a fingerprint of the code it runs when it is built and checks it before every step: a function, class or wiring changed during a run stops it.
- **ProofTrail and the independent verifier.** A sealed run writes a PRE-COMMIT before its first step (code, configuration, frozen criteria, field registry), chains every record, and seals the bundle. A separate verifier, sharing no code with the run, recomputes every link of the chain, down to each checkpoint's field arrays, and withholds the science verdict if anything disagrees, saying why.
- **Input contract and units.** Inputs are checked against a declared contract before a run starts (PRESS), and every reported quantity carries its units (UnitsManager); reports are generated from the sealed evidence (ReportManager).
- **How it is tested.** Each rule has controls that must refuse a wrong input with the rule's own reason; each rule is switched off in turn to show its controls then fail; and operator mutations of the new code are run against the controls. Reviews by independent AI reviewers are reproduced on the code before anything is changed.

**Names.**
- *Aladin θ-Pair* is an approved working name.
- *ACMR* (Aladin Cylindrical Moment Reconstruction) and the *Aladin Axis Anchor* are candidate names. Every originality claim waits for the literature check.
- The admissibility architecture descends from the Founder's ALADIN-LIM Classical 08V limiter ([`Kernels/Aladin_Limiter/`](Kernels/Aladin_Limiter/)).

---

## Quantitative results

*Measured errors, convergence behavior, test conditions, and reported campaign outcomes.*

**Gen I Driver results (v4.0.2, the frozen reference); last updated 29 November 2026.** The following measurements characterize the numerical solver on defined benchmark problems.

### DRV-03 — joint refinement of the wave and decay tests (22–23 November 2026)

DRV-01 refined only $z$ at a fixed $4\times8$ cross-section, and D03, D04 and D06 failed there. DRV-03 refines $r$, $\phi$ and $z$ together up to a new level, $32\times64\times128$, that had never been run, with **DRV-01's original thresholds unchanged** (error $\le 1\%$, order $\ge 1.8$, GPU = CPU 0). All parts ran on an NVIDIA A100; levels 1–3 were previewed in a post-hoc addendum (A1) and are disclosed as such.

| Part | Test | Error at $32\times64\times128$ | Order (level 3→4) | GPU = CPU | Verdict |
|---|---|---:|---:|---:|---|
| A | D03 resistive decay | 0.1846% | 1.799 | 0 | **FAIL** (order) |
| A | D06 ideal Alfvén wave | 0.0112% | 1.620 | 0 | **FAIL** (order) |
| C | D04 Hall wave, branch −1 | 0.0466% | 2.046 | 0 | **PASS** |
| B | D04 Hall wave, branch +1 | 0.0815% | 1.959 | 0 | **PASS** |

**Long-run endurance (Hall-MHD, A100).** The two finest Hall-wave runs are the longest the Driver has completed:

| Run | Steps | Wall time | Recovery events | div B at the end | Final error |
|---|---:|---:|---:|---:|---:|
| D04, branch −1 ($32\times64\times128$) | **245,016** | 4.95 h | **0** | $2.3\times10^{-13}$ | 0.047% |
| D04, branch +1 ($32\times64\times128$) | **454,761** | 9.31 h | **0** | $3.5\times10^{-13}$ | 0.081% |

Both completed without a single local fallback, time-step halving or non-finite value, with $\nabla\cdot\mathbf B$ held at round-off (it starts at $6\times10^{-19}$) and second-order accuracy at the end. Bit-identity with the CPU was checked on the two coarser levels in full and on the first 200 steps of this level; a full CPU run of 454,761 steps at this size was not attempted.

All three tests are now well inside the 1% accuracy threshold, so the DRV-01 accuracy failures came from the coarse cross-section. D03 and D06 still miss the order threshold at this resolution and remain FAIL. The A100 joins the L4 and T4 as hardware on which the Driver reproduces the CPU leg bit for bit.

**Post-hoc diagnosis of the open items (not a change of verdict).** The resistive near-miss led to a defect in UCT-CURL's axis reconstruction, fixed and certified in v1.5 (below). The DRV-01 D13 Hall-heating failure was traced to the test itself: for its off-axis flux tube the Hall term is curl-free, so the reference Poynting divergence is exactly zero and the test compared two vanishing discretisation errors. The absolute spurious Hall heating converges at second order (5.95e-3, 2.13e-3, 5.47e-4, 1.41e-4 at 32², 64², 128², 256²). The D13 FAIL stays in the record; a well-posed Hall-energy test is planned.

### DRV-04R Part A — D03 resistive decay (23 November 2026)

**Driver:** ALADIN v4.0.2-dev · **GPU:** NVIDIA A100-SXM4-40GB · **Result:** **FAIL** under the frozen acceptance criteria. The reported GPU measurements are:

| Grid $(N_r\times N_\phi\times N_z)$ | Relative error | Steps | Runtime |
|---|---:|---:|---:|
| $4\times8\times16$ | 0.95286% | 32 | 2.1 s |
| $8\times16\times32$ | 1.63350% | 208 | 9.7 s |
| $16\times32\times64$ | 0.62464% | 3,321 | 156.2 s |
| $32\times64\times128$ | **0.18014%** | **53,122** | **3,926.9 s** |

**Frozen acceptance verdict:** finest-grid relative error $1.8014\times10^{-3}\leq0.01$ — **PASS**; reported convergence order $1.794<1.8$ — **FAIL**; reported CPU/GPU comparison discrepancy $0$ against a zero tolerance — **PASS** for the compared outputs. **Overall Part A: FAIL.** The coarsest two errors are not monotonic; the two finest grids show a substantial reduction, but do not establish asymptotic second-order convergence on their own.

Relative to the earlier reported D03 result of approximately **0.1846%**, the v1.5 run improves the finest-grid error to **0.1801%**. This is consistent with the axis-ring correction improving a localized contribution while the bulk resistive discretization dominates the global error. Per-ring second-order convergence is separately reported; it does not override the global D03 failure. A $64\times128\times256$ refinement remains **proposed, not completed**. Its reported estimated cost is approximately 850,000 steps and 20 A100 hours; the estimate is not a measured runtime.

### DRV-04R Part C — D04_b-1 re-run with UCT-CURL v1.5 (23 November 2026)

**Driver:** ALADIN v4.0.2-dev · **GPU:** NVIDIA A100-SXM4-40GB · **Status:** **not completed, no verdict.** The finest level was lost to a Colab runtime failure, and the campaign was computed with RESIDUAL v01, which MMS later found defective next to the axis (below); it is superseded by the re-run of the non-axisymmetric Driver tests on RESIDUAL v01.1 (DRV-05).

| Grid $(N_r\times N_\phi\times N_z)$ | Relative error | Steps | Runtime |
|---|---:|---:|---:|
| $4\times8\times16$ | 3.4148% | 148 | 7.4 s |
| $8\times16\times32$ | 0.81548% | 958 | 44.8 s |
| $16\times32\times64$ | 0.19259% | 15,315 | 738.0 s |

The first three levels agree with DRV-03 (UCT-CURL v1.4) to the printed digits: the v1.5 axis correction barely touches this Hall wave.

### MMS-01 and RES-02 — manufactured solutions through the axis, and RESIDUAL v01.1 (23–24 November 2026)

**What was added.** The Driver gained a new verification layer: the **method of manufactured solutions** (MMS) in full 3D. A smooth exact solution — density, pressure, velocity and vector potential all moving in $x, y, z, t$, with an oblique field $B_0 = (0.4, 0.3, 1.0)$ crossing the axis — is imposed with an exact source; the numerical error must then shrink at the scheme's design order. The source enters the conserved variables at every Runge–Kutta stage and the induction equation as an EMF, so constrained transport keeps div B at round-off. Its machinery is self-tested against finite differences to $7\times10^{-13}$, and with MMS switched off the Driver is **bit-identical** to the certified version (six cases, CPU and GPU).

**What it found (MMS-01, kept FAIL).** On RESIDUAL v01, seven of eight variables converged at second order, but $v_r$ only at **1.65**, and its error in the ring of cells touching the axis **grew** with refinement. The truncation error located the cause in the azimuthal momentum: an error growing as $1/\Delta r$ (0.54, 1.1, 2.2, 4.4 at $n_r$ = 8 … 64). The angular-momentum form evaluated its radial term at the volume-mean radius $\bar r$ and its $\phi$ term at $r_c$; for a field crossing the axis their $1/r$ parts no longer cancel. Axisymmetric tests cannot see this.

**The fix — RESIDUAL v01.1 (one line).** Both terms at the same radius $\bar r$. Axisymmetric runs (the README Z-pinch, Sod) are bit-identical to v01; angular momentum is conserved to round-off.

**RES-02 — certification of v01.1: 5/5 PASS** against thresholds approved before any run (GPU legs on NVIDIA L4 and A100; CPU legs bit-identical):

| Part | Physics | L1 order $32\to64$, lowest of 8 variables | $v_r$ | max div B | Verdict |
|---|---|---:|---:|---:|---|
| I | ideal | **1.952** | **2.001** | $1.4\times10^{-14}$ | **PASS** |
| R | resistive, $\eta = 0.02$ | **1.855** | **1.972** | $1.2\times10^{-13}$ | **PASS** |
| H | Hall, 0.02 (82,278 steps at the finest level) | **1.859** | **1.910** | $2.7\times10^{-13}$ | **PASS** |
| N | negative control ($\eta$ left out of the source) | B order **0.61** (must be ≤ 1) | — | $2.6\times10^{-14}$ | **PASS** |
| 0 | self-test · axisymmetric bit-identity · angular momentum · axis-ring error bounded | — | — | — | **PASS** |

The $v_r$ error in the axis ring at $64\times128\times128$ dropped **43-fold** and now shrinks with refinement; every GPU state of the levels 8–32 equals the CPU leg's to the last bit. The report discloses the previews, both GPU attempts of the Hall part and the rebuild of its finest-level record from the checksummed run-1 bundle.

**Archive:** [RESIDUAL v01.1, Zenodo record 24498958](https://zenodo.org/records/24498958).

**Consequence.** Every non-axisymmetric Driver result computed with v01 (Alfvén and Hall waves, resistive decay, the m = 1 kink, the D13 flux tube) changes slightly; they are being re-run on v01.1 (DRV-05). Axisymmetric results are unchanged to the bit.

### UCT-CURL v1.5 — cylindrical-axis correction (reported verification)

UCT-CURL v1.5 corrects the near-axis conversion of azimuthal face-averaged radial magnetic fields to point values before Cartesian-axis reconstruction. Reported dedicated **CURL-07: 9/9 criteria PASS**, including tested CPU/GPU output agreement. At the finest reported uniform-field axis test, the spurious-current error decreased from approximately $6.42\times10^{-3}$ (v1.4) to $1.741\times10^{-6}$ (v1.5), about **3,700-fold**. The reported convergence order for that axis test is approximately **2.998**, not a claim that the entire CURL operator is third-order. In a separate axis-ring resistive-decay diagnostic, the reported relative rate error changed from **−1.369%** to **+0.0178%** at $64\times128\times256$. The normalized Z-pinch and annular-grid regression results were reported preserved. These measurements characterize the tested cylindrical-curl configurations.

**Archive:** [UCT-CURL v1.5, Zenodo record 24465267](https://zenodo.org/records/24465267). 

### UCT-CURL v1.6 — the axis current of odd azimuthal modes (25 November 2026)

A new benchmark set, **AXJ-01**, feeds UCT-CURL exact current fields through the axis: power laws ($B_\phi=r^3, r^5$), $\sin kr$, the Bessel pair $B_\phi=J_1(kr)\to J_z=kJ_0(kr)$, and the Bessel eigenmodes $A_z=J_m(kr)\cos m\phi$ for $m=1\ldots4$, which carry the exact axis regularity of every azimuthal mode. Its criteria were hashed before it ran. On v1.5 it **failed for the odd modes**: the current in the ring touching the axis converged at first order for $m=1$ (the kink) and $m=3$ (orders 1.02, 1.05), while even modes were second order. The cause: $B_\phi$ is a radial average on its face (what constrained transport carries) but was rotated together with point values of $B_r$; the $O(\Delta r^2)$ mismatch was divided by $r\Delta\phi$. v1.6 converts $B_\phi$ to its point value first (three lines, the radial twin of the v1.5 fix). The axis-ring current is now **third order** for $m=1$ and $m=3$ (error at 128 × 256: $3.1\times10^{-2}\to2.0\times10^{-4}$ for the kink mode). **CURL-08: 11/11 PASS**; the README Z-pinch and every annulus grid are bit-identical to v1.5; 93 arrays identical on GPU (L4) and CPU. Disclosed: the AXJ grids had been run on a scratch prototype before CURL-08 was frozen.

**Archive:** [UCT-CURL v1.6, Zenodo record 24532856](https://zenodo.org/records/24532856).

### DRV-05 — the non-axisymmetric Driver tests on RESIDUAL v01.1 (24–25 November 2026)

| Part | Test | Result | Verdict |
|---|---|---|---|
| K | Kink $m=1$ growth vs ORACLE-2 | **0.690%** (v01: 0.734%), order **3.03**, purity 5e-5 | **PASS** |
| A | D03 resistive decay · D06 Alfvén wave | **0.180%**, order 1.794 · **0.0111%**, order 1.614 | **FAIL** (order), kept |
| B | Hall wave, D04 $b=+1$ | **0.0814%**, order **1.957**, 454,759 steps on an L4 (11.7 h, 33 checkpoints) | **PASS** |
| C | Hall wave, D04 $b=-1$ | **0.0466%**, order **2.048**, 245,017 steps | **PASS** |

All four parts are GPU = CPU bit-identical. Post-hoc diagnosis of D06 (not a change of verdict): doubling $z$ cuts its error 4×, doubling $r$ changes nothing and doubling $\phi$ makes it worse — time and space errors cancelling under the axis time step, not a solver defect. D03 stays open.

### Linear sausage and kink instability growth

The Driver's measured linear growth rates are compared with separately computed eigenvalue references. The results below distinguish the **reference growth rate** from the **measured numerical growth rate**.

| Benchmark | Mode / axial wavenumber | Independent reference growth | Finest reported Driver growth | Relative error | Assessment |
|---|---|---:|---:|---:|---|
| Sausage (DRV-01 D07) | $m=0$, $k=4\pi$ | $0.2824957824$ | See DRV-01 report | **0.8289%** | Individual benchmark PASS |
| Kink (DRV-02 K01) | $m=1$, $k=2\pi$ | $0.4681760091$ | **0.464741** | **0.7337%** | **PASS** (run 3, all five criteria) |

#### Kink K01: three-grid GPU convergence

| Grid $(N_r\times N_\phi\times N_z)$ | Measured growth | Relative error | Mode-contamination metric | Steps | Runtime |
|---|---:|---:|---:|---:|---:|
| $16\times8\times16$ | 0.289205 | 38.23% | $4.41\times10^{-3}$ | 1,973 | 85.1 s |
| $32\times16\times32$ | 0.441313 | 5.738% | $8.69\times10^{-4}$ | 7,896 | 305.0 s |
| $64\times32\times64$ | **0.464741** | **0.7337%** | $9.82\times10^{-5}$ | 31,597 | 1,608.4 s |

The reported K01 refinement order is **2.967** between the two finest levels (a benchmark-specific estimate, not a global solver order). Growth-rate error decreases monotonically, and the reported mode-contamination metric falls with refinement. These observations support the correct linear $m=1$ growth dynamics **for this benchmark and fitting procedure**; they do not by themselves establish all nonlinear kink dynamics or universal third-order accuracy.

**K01 run history:** run 1 crashed while building its initial state (a harness bug, fixed as change K-a). Run 2 passed the four physics criteria (growth error $\leq5\%$, observed order $\geq1.5$, monotonic error reduction, contamination metric $\leq10^{-2}$) but **FAILED** the frozen CPU/GPU *bitwise-equality* criterion. Across the 24 compared arrays, the maximum reported absolute CPU/GPU difference was $6.50\times10^{-11}$ for the $16\times8\times16$ case, $7.90\times10^{-12}$ for $32\times16\times32$, and $1.31\times10^{-14}$ for a separate 500-step segment. The uploaded K01 archive includes the CPU leg and source; the GPU numbers above are transcribed from the separately supplied GPU run log.

### K01 Run 3: frozen-state CPU/GPU reproducibility, and the final PASS

Run 3 archive: `ALADIN_driver_v40_K01_run3.tar.gz` · reported SHA-256 `f267205d731eeec93a5d20a0105ed5cc1d5ebf07783889eef018b59b041e2885`. This is a reported archive identifier, not an independently verified file hash in this README.

| Comparison | Differing values | Maximum absolute difference | Scope |
|---|---:|---:|---|
| Initial state rebuilt on Run 3 machine versus frozen CPU-leg initial state | 18,198 | $1.1\times10^{-16}$ | Initial-state construction |
| GPU versus CPU from the **same frozen state** | **0** | **0** | $16\times8\times16$, full 1,973 steps; compared outputs |
| GPU versus CPU from the **same frozen state** | **0** | **0** | $64\times32\times64$, first 500 steps; compared outputs |

The probe confirmed the cause: the initial state is built from a LAPACK eigenvector and a BLAS interpolation whose last bits differ between machines. With the initial states frozen on the CPU-leg machine (change K-b, disclosed before run 3), **K01 run 3 PASSED all five criteria**, with the same growth rates and **0 differing values** between GPU and CPU. The run-2 FAIL stays in the record. The full K01 campaign, its run history and the evidence bundles are published in the ALADIN Driver v4.0.1 report (DRV-02).

### K01 reproducibility and physical setup (DRV-02)

The accompanying `ALADIN_driver_v40_K01.tar.gz` research archive contains the Driver source, the K01 test harness (`drv/tests/kink01.py`), the independent Chebyshev spectral reference (`drv/tests/oracle_cheb_pinch.py`), and the CPU-leg results (`drv/tests/kink01_cpu_results.json`, `drv/tests/kink01_cpu.out`). **The archive supplied here documents the CPU leg; the three-grid GPU measurements in the table above originate from a separately reported GPU run .**

The benchmark evolves the normalized cylindrical equilibrium $\rho=1$, $B_\phi=r/2$, $J_z=1$, $P(r)=1-r^2/4$, $\mu_0=1$, $\gamma=5/3$, inside a **conducting wall at $r=1$**, with periodic axial boundary conditions and $z$-domain length 1. The initial $m=1$ kink perturbation has axial wavenumber $k=2\pi$ and amplitude $\varepsilon=10^{-5}$; its magnetic perturbation is constructed from a vector potential to respect the discrete magnetic constraint. The reported growth rate is a linear fit to $\log A(t)$ over **$t\in[2,15]$**. The *mode-contamination metric* is the fraction of kinetic energy outside the targeted Fourier-mode pair $(m,n)=\pm(1,1)$ at $t=15$; smaller is better.

The archive's **CPU results** reproduce the first two growth-rate measurements: $0.2892051903$ on $16\times8\times16$ (1,973 steps) and $0.4413132821$ on $32\times16\times32$ (7,896 steps). Its CPU result object is explicitly labelled `COMPLETED (no checks declared)`, **not** a CPU campaign PASS. The GPU leg reaches $0.464741$ on $64\times32\times64$. Under the frozen thresholds, run 2 failed the exact CPU/GPU equality check and run 3, from frozen initial states, passed all five. 

**Planned higher-resolution refinement:** preserving the existing grid aspect ratio and doubling all three grid dimensions would produce $128\times64\times128$ and $256\times128\times256$ runs, subject to GPU memory and time budgets. These are proposed tests, not achieved benchmarks.

### Driver DRV-01: coupled verification snapshot

The reported DRV-01 campaign achieved **9 PASS / 4 FAIL** across 13 tests. Passing tests include static pinch equilibrium, closed-system conservation, a Sod shock benchmark, sausage growth, checkpoint restart, recovery, ablation sensitivity, a tested CPU/GPU final-state comparison, and performance/memory reporting. The four failures (**resistive diffusion, Hall-wave convergence, ideal Alfvén-wave convergence, and resistive/Hall energy consistency**) stay in the record. Their follow-up is reported above: DRV-03 brought all three wave and decay errors well inside 1% and passed the Hall wave on both polarities; resistive decay and the Alfvén wave still miss the convergence-order threshold; the Hall-energy test was found to be ill-posed. Further detail is in the DRV-03 section.

**Independent spectral oracle:** the reported Chebyshev-collocation calculation gives sausage growth $0.2824957824$ at $m=0,k=4\pi$ and kink growth $0.4681760091$ at $m=1,k=2\pi$, stable to the displayed digits under the reported spectral refinements. 

**Next qualification:** A100 high-resolution studies, further eigenfunction comparisons, CPU/GPU numerical reproducibility diagnostics, and resolution-controlled coupled tests. Further high-resolution runs are **planned, not completed results**; the next aspect-ratio-preserving grids are $128\times64\times128$ and $256\times128\times256$.

---

## The eleven kernels — purpose and archival references

*What each numerical component does, with links to the corresponding published records.*

The eleven Driver execution slots are mapped to eight individually archived subsystem families. The **evidence notes** identify distinctive capabilities or reported test results for each slot; they are not claims of completed end-to-end qualification. Each link below identifies the corresponding Zenodo record (DOI prefix `10.5281/zenodo.`). **An archival DOI establishes a citable research release, not automatically full Driver-integrated qualification.** Versions and acceptance evidence should be checked against each release's source hash and verification report.

| # | Driver kernel | Purpose and evidence | Zenodo archive |
|:--:|---|---|---|
| 01 | **PRIM** | Recovers density, velocity, thermal pressure and other primitive quantities from conserved MHD variables; applies admissibility checks and floors; low-β and FP32 cancellation remain challenging. | [10.5281/zenodo.24403809](https://doi.org/10.5281/zenodo.24403809) |
| 02 | **GYRO / Entropy** | Reconstructs gyrotropic kinetic closure quantities, including parallel/perpendicular pressure and validity/fallback diagnostics; coupling anisotropic stresses to evolution is a separate milestone. Reported 19/19 CPU and 22/23 GPU checks (one harness-parser issue); ~93% closure success across 4,000 mixtures. | [10.5281/zenodo.24383948](https://doi.org/10.5281/zenodo.24383948) |
| 03 | **G2 / Geometry Algebra** | Computes read-only octonion/G₂ and MHD-gradient invariant diagnostics; introduces no additional force in the default model. 122/122 checks and second-order convergence on selected cylindrical gradient tests; diagnostic, not a new force. | [10.5281/zenodo.24376742](https://doi.org/10.5281/zenodo.24376742) · [G2 v01 self-test: 10.5281/zenodo.24369578](https://doi.org/10.5281/zenodo.24369578) |
| 04 | **HLLD-R** | Resolves approximate MHD Riemann problems across radial faces, including cylindrical radial-direction fluxes. cylindrical MHD wave/flux handling with fallback and health diagnostics; shared HLLD release. | [10.5281/zenodo.24408600](https://doi.org/10.5281/zenodo.24408600) (shared HLLD release) |
| 05 | **HLLD-φ** | Resolves MHD fluxes across azimuthal faces with cylindrical geometry and direction-aware state handling. Direction-aware φ fluxes needed for non-axisymmetric evolution, including kink modes; shared HLLD release. | [10.5281/zenodo.24408600](https://doi.org/10.5281/zenodo.24408600) (shared HLLD release) |
| 06 | **HLLD-Z** | Resolves MHD fluxes across axial faces and contributes to the three-dimensional finite-volume update. Completes the three-direction MHD flux system; shared HLLD release. | [10.5281/zenodo.24408600](https://doi.org/10.5281/zenodo.24408600) (shared HLLD release) |
| 07 | **RESIDUAL** | Combines directional flux divergences and cylindrical geometric/source terms into the conserved-state time derivative. v01: 11/11 GPU and 7/7 CPU checks; near-second-order annular convergence and a stationary Z-pinch. v01.1 corrects the angular-momentum term next to the axis, found by MMS (RES-02: 5/5 PASS). | [v01.1: 10.5281/zenodo.24498958](https://doi.org/10.5281/zenodo.24498958) · [v01: 10.5281/zenodo.24404520](https://doi.org/10.5281/zenodo.24404520) |
| 08 | **UCT-EMF** | Builds edge-centred electromotive forces for constrained transport, with ideal, Hall and resistive contributions as configured. Hall/resistive edge EMFs, reported stationary pinch and axis-closure improvements; perturbed nonideal tests remain important. | [10.5281/zenodo.24405701](https://doi.org/10.5281/zenodo.24405701) |
| 09 | **UCT-CURL** | Reconstructs current density from magnetic fields in cylindrical geometry; v1.3 completed 50 tests, v1.4 added bit-identical GPU = CPU evaluation, v1.5 corrects the near-axis reconstruction (CURL-07: 9/9 PASS), and v1.6 makes the axis current third order for odd azimuthal modes (CURL-08: 11/11 PASS). | [v1.6: 10.5281/zenodo.24532856](https://doi.org/10.5281/zenodo.24532856) · [v1.5: 10.5281/zenodo.24465267](https://doi.org/10.5281/zenodo.24465267) · [v1.4: 10.5281/zenodo.24417336](https://doi.org/10.5281/zenodo.24417336) |
| 10 | **E-GLM** | Propagates and damps numerical magnetic-divergence errors through an extended generalized Lagrange multiplier cleaning subsystem. reported divergence monitoring and near-roundoff projection in selected configurations. | [10.5281/zenodo.24395791](https://doi.org/10.5281/zenodo.24395791) |
| 11 | **UCT-ASSEMBLY** | Applies the edge-EMF curl to staggered magnetic faces and assembles the constrained-transport magnetic update, including the axis closure. It ships and is certified inside the UCT-EMF release (Driver slot "08+11"). | [10.5281/zenodo.24405701](https://doi.org/10.5281/zenodo.24405701) (shared UCT-EMF release) |

**Evidence mapping.** The eight Zenodo subsystem records above are drawn from the accompanying `ALADIN_8_Kernel_Subsystem_READMEs.zip` index. The G2 v01 self-test DOI is retained from the previous project README. A single HLLD release is cited for all three directional execution slots; this is not three independent archived publications. UCT-ASSEMBLY (slot 11) has no record of its own: it is part of the UCT-EMF release, as the Driver's kernel registry states.

**Kernel and solver results.** The archived subsystem tests and integrated Driver benchmarks are presented separately, with individual results and acceptance status in the tables above.

---

## Verification

*Subsystem checks and integrated acceptance are reported separately; both successful and failed tests remain visible.*

Each kernel is intended to pass a dedicated test campaign before final acceptance and integration. Its source is frozen by SHA-256 hash, its results are compared against independent analytical references, with CPU/GPU and precision coverage documented per campaign rather than assumed for every kernel.

Experiment archives include source versions, configurations, raw measurements and reproduction instructions.

**UCT-CURL v1.3** completed five campaigns (50 tests): second-order convergence against independent analytical, exact-discrete and DEC references, including Bessel force-free fields, the Z-pinch and helical perturbations, on CPU and GPU in FP32 and FP64. The campaign reports also record its known limitations: it is not a mimetic operator (div J ≠ 0 at truncation level) and grid-scale checkerboard modes of B are invisible to it. v1.4 added a bit-identical GPU = CPU evaluation, and v1.5 corrects the near-axis reconstruction for fields that cross the axis (CURL-07, 9/9 PASS; summarised in [Quantitative results](#quantitative-results)); full coupled qualification remains incomplete. A DEC-based successor, `uct_curl_v02`, with edge-centred currents and exact discrete identities, is planned.

**G2 v01** ([10.5281/zenodo.24369578](https://doi.org/10.5281/zenodo.24369578)) passes 122/122 self-test checks on CPU and GPU: octonion identities, Z-pinch and helical reference fields against an independent implementation, second-order convergence against an analytic oracle, rotation and Galilean invariance, and negative controls that fire as designed. Its main exact result: in the default mode the pulled-back G₂ 3-form equals Re det ∇(u + i b), a combination of the classical Elsässer gradient invariants. An independent MHD study (turbulence and a kinking Z-pinch) found no additional predictive power in the regimes tested; these negative results are published with the kernel. Behaviour inside the coupled Driver is future work.

**Manufactured solutions (MMS).** The Driver can run any problem with an exact source term, so a chosen smooth solution becomes the exact answer and the convergence order of the full coupled solver can be measured directly — ideal, resistive and Hall MHD, through the axis, in 3D. The source manager is off by default and proved bit-neutral when off; a negative control (a term deliberately left out of the source) shows that the test detects a missing term. MMS-01 found a real axis defect in RESIDUAL v01 on its first run; RES-02 certified the fix (see [Quantitative results](#quantitative-results)).

Subsystem verification and coupled solver testing are documented independently.

## ALADIN OpenScience — Establishing Trustworthy Computational Evidence

*The methodology this project is built on: how every result here is produced, judged, preserved and handed over for others to check.*

**ALADIN OpenScience** is a framework of its own. It is being prepared as a standalone release (ALADIN OpenScience v1.0), and the ALADIN Driver is its first full case study: every campaign in this README was run under it.

Open Science makes research accessible, transparent, reproducible and independently verifiable. Its principle is simple: **scientific conclusions should rest on evidence that others can examine, reproduce and challenge, not on trust in the researcher.** ALADIN tests unconventional ideas in the open, which only means something if the standard of evidence is higher, not lower. That standard is built into the instrument itself as eight pillars, one for each way an experiment can go wrong.

**The evidence chain.** A result in ALADIN passes through every pillar in order:

> **MMS** checks the mathematics → **ByteWise** freezes the criteria before the run → **REC** carries the run through interruptions → **ByByte** reproduces it bit for bit → **MakeReport** documents everything, failures included → **Bundle** seals the evidence with SHA-256 → **ORACLE** makes sure the references and instruments that judged it were themselves qualified → **ProofTrail** links every conclusion back, step by step, to the evidence it rests on.

| Pillar | Responsibility | Question it answers | Threat it addresses |
|---|---|---|---|
| **MMS** | Mathematical verification | Are we solving the equations correctly? | Incorrect numerical mathematics |
| **ByteWise** | Scientific integrity | Are the results judged fairly? | Moved or manipulated acceptance criteria |
| **ByByte** | Numerical reproducibility | Does the experiment give the same answer again, to the last bit? | Hidden, irreproducible numerics |
| **MakeReport** | Evidence transparency | Can another researcher see exactly what happened? | Undocumented experiments, concealed failures |
| **Bundle** | Evidence preservation | Does the evidence survive without the original machine? | Lost or altered evidence |
| **REC** | Computational continuity | Can an interrupted experiment continue without changing its result? | Corrupted checkpoints, silent recovery errors |
| **ORACLE** | Verification of the verifiers | Can the references and instruments that judge a result be trusted themselves? | Defective references, unqualified instruments |
| **ProofTrail** | Traceability | Can every conclusion be followed back to the exact evidence it rests on? | Conclusions detached from their evidence, broken or unverifiable chains |

### 1. MMS — verify the mathematics
A known solution is manufactured, its source terms are derived exactly, and the code must reproduce it at the expected order. ALADIN uses this alongside analytical benchmarks, independent oracles, convergence studies and negative controls (a test that must fail when a term is removed). **RES-02** is the example: ideal, resistive and Hall MHD with an exact solution crossing the axis in full 3D; its predecessor **MMS-01 failed** and found a real defect next to the axis (RESIDUAL v01 → v01.1). MMS verifies the implementation; it does not by itself show that the physical model describes nature.

### 2. ByteWise — protect the acceptance criteria
- Pass/fail thresholds are written down and frozen **before** a test runs; the test files are hashed (SHA-256), so any later change to a threshold, by anyone including the author, is detectable. Hashes do not prevent a change; they expose it.
- **GPU = CPU** means the SHA-256 hashes of the compared arrays are identical, **within each campaign's stated comparison scope** (which grids, fields and step counts were compared). That scope is recorded in each campaign's thresholds and report. It is not a claim that every run of every configuration is bit-identical across hardware.
- Anything seen before the freeze (a preview, a plumbing run) is disclosed in the campaign's header. After a run starts, only the harness may be fixed, never the thresholds, and every change is disclosed with its reason.
- Development experiments and formal campaigns are kept distinct. Example: the stable modes of **AXM-01/AXM-02** have frequency errors below 0.5 %, damping and mode contamination that pass, and bit-identical GPU = CPU — and still **FAIL**, because the frozen convergence order is not met. The FAIL stays; the cause is being investigated.

### 3. ByByte — reproduce the numbers, bit for bit
- The Driver must give **bit-identical results** on CPU and GPU in FP64, with a tolerance of exactly zero, within each campaign's documented scope. It does, on NVIDIA L4, T4 and A100.
- When it did not, the cause was hunted down and fixed, and every story is published: a `x ** 2` that CUDA and NumPy round differently; initial states that LAPACK builds differently on two machines; a start-up divergence projection that uses NumPy's FFT on the host even in a GPU run; an end time derived from a LAPACK eigenvalue. The lesson: every number that shapes a run is either computed by the certified kernels or frozen from one machine.
- Identical source code is not enough. In LAYER3-01 the same NumPy version gave different last bits for `exp` and `pow` on CPUs with and without AVX-512, because NumPy chooses its machine code at run time. A preflight caught it before the campaign started. The fix pins the arithmetic environment of the campaign's processes, checks the effective dispatch, and refuses to run otherwise. Hardware support is added as qualified execution profiles, never by overwriting a verified path.
- Bit identity does not prove correctness — two implementations can reproduce the same mistake. That is why MMS and ByByte complement each other.

### 4. MakeReport — document the complete experiment
Every formal campaign produces a structured record: the mathematics, the source versions and hashes, the hardware, the numerical parameters, the frozen thresholds, the execution history, every measurement, the verdict, and the failures and limitations. A report explains what happened, not just PASS or FAIL. **A failed experiment gets the same documentation as a successful one.**

### 5. Bundle — preserve and distribute the evidence
Each test runs inside a bundle manager that seals the configuration, raw measurements, log and verdict with SHA-256 checksums. Each release ships its code, campaigns, bundles and report, archived on Zenodo with a DOI, so any number in this README can be traced to the files that produced it — independently of the Colab session or GPU that made them.

### 6. REC — protect the interrupted experiment
Recovery is a tested claim, not an assumption. Long GPU runs checkpoint every 20 minutes and back up to Google Drive; a preflight refuses to start if any file needed at the end is missing; saved work cannot be overwritten by accident; results are packed and downloaded automatically. **REC-01** (26 November 2026, [10.5281/zenodo.24563970](https://doi.org/10.5281/zenodo.24563970)) proves the continuity: a resumed run follows the uninterrupted one step for step, to the last bit, for ideal, resistive and Hall MHD, after three hard kills, on CPU and GPU (**15/15 PASS**); damaged, truncated or foreign checkpoints are refused. Its first run **failed** — a crash *during* a save destroyed the only checkpoint — and the checkpoint manager now writes one atomic file per checkpoint with its hash inside and keeps the previous one. Real Colab disconnects and a browser closed by accident have since been recovered this way, bit-identically.

*Bundle protects the evidence of the experiment. REC protects the continuity of the experiment itself.*

### 7. ORACLE — verify the verifiers
Every test is judged by something: a reference solution, an oracle code, a certificate checker. ORACLE requires that those judges are qualified before they are allowed to judge, and that an instrument which cannot establish its answer says so. It was added on 8 December 2026. Example of what it guards against: STATIC-01 v1.1 failed because of a precision leak in its *reference* code, not in the method under test.
- **ORACLE v1.1** (methodology and the campaign 01 specification, MIT): [10.5281/zenodo.24978825](https://doi.org/10.5281/zenodo.24978825).
- **Campaign 01**, a blind certification: the Founder's public commitment ([10.5281/zenodo.24980963](https://doi.org/10.5281/zenodo.24980963)), the operator's attempt set sealed before the reveal ([10.5281/zenodo.24981256](https://doi.org/10.5281/zenodo.24981256)), the answer-key reveal ([10.5281/zenodo.24981464](https://doi.org/10.5281/zenodo.24981464)), and the result: **certification withheld** ([10.5281/zenodo.24981830](https://doi.org/10.5281/zenodo.24981830)). An instrument that can refuse to certify is the point.

### 8. ProofTrail — trace every conclusion to its evidence
Principle: **traceability**. Every conclusion carries a verifiable trail back to its evidence: which run, which code, which frozen criteria, which records, in which order. ProofTrail was qualified as Pillar VIII on 16 December 2026 (**PTQ-01**, within its frozen scope: official scoring and an independent replay, **166/166 PASS**), with every failure, defect and correction kept in the record and no qualification claimed beyond that scope: [Zenodo record 25293947](https://zenodo.org/records/25293947). In Driver v5.0 it becomes part of every sealed run: a PRE-COMMIT written before the first step, a chain of records during the run, a seal at the end, and an independent verifier that walks the whole trail again and withholds the verdict, with its reason, if any link disagrees.

The earlier comparison campaigns (CMP-01…03) ran under the first six pillars; ORACLE and ProofTrail were added after them.

**ProofTrail applied to the lab itself (22 December 2026).** The ALADIN research history was put under its own trail: every file from the start of the Open Science workspace (16 November 2026) to Gen II, each with its SHA-256 fingerprint, original date, origin and place in the archive. Every campaign and every fix has its own folder, numbered in the order the work began, with passes and failures kept side by side. An audit in a separate pass re-read every file of the arranged archive and found **all 76,647 ALADIN files byte-identical** to the locked ledger. The ledger is sealed by a single master fingerprint (`d1e18e50352815d7c478e70d3a2559810fb453baee0279fbec5636ac3ebfe5e2`), and each future version opens with the fingerprint of the one before it. Earlier work is anchored independently by this repository's commit history (from 9 November 2026) and by the Zenodo DOIs. Lab logs and AI review rounds stay private and are not part of the public ledger.

**Published: [Aladin ProofTrail v1.0, DOI 10.5281/zenodo.25560350](https://doi.org/10.5281/zenodo.25560350).** The released work (38,853 files, 22.93 GB, 13 archives) is published in full; work still in development (Gen II, accuracy layers) is listed by salted commitment and will be published with Driver v5.0 as version 2.0. The record carries the public ledger (77,463 entries), a verifier anyone can run (`VERIFY_PROOFTRAIL.py`), the verification report and the documented exclusions. The deposit was verified before publication with that same verifier: **38,853 of 38,853 files VERIFIED, verdict PASS**, and all 19 files of the published record match its deposit manifest.

### Failures stay in the record
- A FAIL is never deleted, renamed or re-run until it passes. It stays FAIL, with what it measured and why.
- Mistakes are published too: a test later found to be ill-posed (DRV-01 D13, Hall heating) keeps its FAIL with the explanation, and kernel defects found by the Driver were fixed in new, separately certified versions: UCT-CURL v1.4 near the axis (→ v1.5) and for odd azimuthal modes (AXJ-01 FAIL kept → v1.6), and RESIDUAL v01, whose axis error was found by manufactured solutions (MMS-01 FAIL kept → v01.1).
- Negative results are published with the work: the G₂ diagnostic study found no extra predictive power in the regimes tested, and says so.

### Established physics and open hypotheses are kept apart
- The Driver and its benchmarks are tested against exact solutions and independent references; those results stand on their own.
- Cosmological ideas are treated as **hypotheses under test**. They are claimed only through predictions written down before the experiment, which the experiment could have proved wrong.

### What these pillars are, and are not
The individual practices are established methods; ALADIN's contribution is to integrate them into one explicit methodology, built into the instrument rather than added after the experiment. They are internal ALADIN standards, not external certifications, and they do not replace independent replication, peer review, physical validation or comparison with established codes — they make those easier and more meaningful.

- The code is MIT-licensed; reports, data and bundles are on Zenodo; anyone can reproduce a result from its bundle.
- AI assistance is declared openly (see [The ALADIN Lab](#the-aladin-lab)); research direction and scientific responsibility remain with the author.
- Independent reproduction by others is welcome and is the strongest check of all.

> **MMS** verifies · **ByteWise** protects · **ByByte** compares · **MakeReport** documents · **Bundle** preserves · **REC** restores · **ORACLE** audits the judges · **ProofTrail** traces
>
> Open Source · Open Methods · Open Results · Open Failures · Open Evidence
>
> **Never ask the scientific community to believe a result that you could instead give them the means to verify.**

---

## ALADIN Online Command Center

**[huggingface.co/spaces/aladinibz/PlasmaCosmology](https://huggingface.co/spaces/aladinibz/PlasmaCosmology)**

The Driver connects to an online research environment through its **Adaptive Intelligence Layer (AIL)**. Experiments upload selected diagnostics, which can then be visualised, compared across runs and analysed with AI assistance to identify trends, anomalies and follow-up experiments.

---

## Roadmap

The order of the work; no dates.

1. **Gen I, done.** Driver v4.0.2 is released, frozen, and compared head to head against Athena++, PLUTO and MPI-AMRVAC (CMP-01…03), with every win, loss and failure published.
2. **Gen II, in progress.** ALADIN Driver v5.0, *Second-Generation Computational Plasma Research Driver*, for classical Z-pinch work:
   - **reconstruction accuracy and admissibility** (LIM-01: ACMR-4, Aladin θ-Pair, positivity through time integration);
   - **the v5.0 architecture:** the Aladin Field Registry (FR-01: named fields, named checkpoints, sealed runs checked end to end), then the **Aladin Diagnostics Registry and DiagnosticsManager** (DR-01: every diagnostic declared with its formula, units and the fields it reads);
   - then GYRO coupling (anisotropic MHD), the ExperimentManager and ScienceManager, the Adaptive Intelligence Layer (AIL) and performance work;
   - then a second comparison round, including MRI at 256 grid, and the v5.0 release.
3. **Publications.** A flagship Driver paper, the Aladin Z-Pinch Far-Wall Benchmark paper, and a Technical Reference Manual with a user guide.
4. **Experiments with the Driver.** The ALADIN stability law (v0.9 revision), the J0 test, galactic-disk rotation and a Milky Way model.
5. **Gen III (v6.0).** Plasma–vacuum and relativistic physics.

---

## Research programs

| Program | Focus | Directory |
|---|---|---|
| **Z-pinch** | Equilibrium, confinement and benchmarks | [`Z-pinch/`](Z-pinch/) |
| **J × B** | Lorentz-force dynamics and plasma self-organisation | [`JxB/`](JxB/) |
| **Kink** | $m=1$ current-driven instability | [`Kink/`](Kink/) |
| **Sausage** | $m=0$ pinch instability | [`Sausage/`](Sausage/) |
| **Birkeland** | Field-aligned current systems | [`Birkeland/`](Birkeland/) |
| **Galactic Disk** | Magnetized disks and galactic rotation | [`GalacticDisk/`](GalacticDisk/) |
| **Gravity** | Gravitational forces compared with electromagnetic ones | [`Gravity/`](Gravity/) |
| **TRIPLE-J** *(planned)* | Lundquist field: stability, helicity conservation, Taylor relaxation | [`TripleJ_Lundquist/`](TripleJ_Lundquist/) |
| **Stability law** *(planned)* | Full test of the ALADIN stability law, v0.9 revision | [`StabilityLaw/`](StabilityLaw/) |
| **SOLAR-01** *(planned)* | Solar-flare spectral investigation | [`SolarFlare_SOLAR-01/`](SolarFlare_SOLAR-01/) |
| **Solar system** *(planned)* | The second astrophysical programme | [`SolarSystem/`](SolarSystem/) |
| **Milky Way** *(planned)* | A Milky Way model as a plasma laboratory | [`MilkyWay/`](MilkyWay/) |

Driver generations: [`GenII_Driver_v5.0/`](GenII_Driver_v5.0/) (in development) · [`GenIII_Driver_v6.0/`](GenIII_Driver_v6.0/) (planned).

---

## Repository structure

```text
Aladin-Plasma-Cosmology/
├── AladinDriver/                       # Driver framework; v4.0.2/ = Gen I release (code, report, CPU/GPU evidence)
├── AladinOracle/                       # ORACLE v1.1 and campaign 01 (frozen specification, audits, checksums)
├── AladinOpenScience/                  # ALADIN OpenScience: the eight pillars and their evidence
│   └── 01_MMS/ … 08_ProofTrail/        # one folder per pillar: what it is, its evidence and its DOIs
├── Kernels/                            # The kernels and their test campaigns
│   ├── PRIM/ Entropy/ GeometryAlgebra/ # slots 01-03 (Entropy = GYRO closure)
│   ├── HLLD/ Residual/ EMF/ Curl/ GLM/ # slots 04-10
│   ├── UCT_Assembly/                   # slot 11 (certified inside the UCT-EMF release)
│   └── Aladin_Limiter/                 # ALADIN-LIM admissibility limiter: technical reports (v0.3.27, Volumes II-III, Classical 08V)
├── Aladin_Far-Wall_Zpinch_Benchmark/   # the Aladin Z-Pinch Far-Wall Benchmark (paper, references, fit script, mode tables)
├── Z-pinch/                            # Z-pinch studies and benchmarks
├── JxB/                                # Lorentz-force studies
├── Kink/  Sausage/                     # Pinch instabilities
├── Birkeland/                          # Field-aligned currents
├── GalacticDisk/  Gravity/             # Astrophysical applications
├── GenII_Driver_v5.0/                  # Gen II: v5.0 plan and status (code published at the release)
├── GenIII_Driver_v6.0/                 # Gen III (planned): plasma–vacuum and relativistic physics
├── TripleJ_Lundquist/  StabilityLaw/   # Planned experiments
├── SolarFlare_SOLAR-01/  SolarSystem/  MilkyWay/  # Planned astrophysical programmes
├── cmp01/                              # CMP-01: ALADIN vs Athena++ (report, bundle, records)
├── cmp02/                              # CMP-02: ALADIN vs PLUTO 4.4
├── cmp03/                              # CMP-03: ALADIN vs MPI-AMRVAC v3.2 (final report v1.0.1, results bundles)
├── RELEASES.md                         # Release Register: every Zenodo DOI by category
├── REPRODUCING.md                      # How to verify and reproduce a result
├── LIMITATIONS.md                      # Known limitations, kept FAILs and open items
├── CITATION.cff
└── LICENSE
```

## Getting started

```bash
git clone https://github.com/aladinibz/Aladin-Plasma-Cosmology.git
cd Aladin-Plasma-Cosmology
```

Requires Python ≥ 3.10 and NumPy; GPU runs need CuPy and an NVIDIA GPU with a matching CUDA 12.x driver. Each experiment directory includes its own launcher and documentation.

**Status:** active development.
- **Gen I (v4.0.2):** released, frozen, and compared against three established codes. The coupled Driver reproduces its CPU results bit for bit on NVIDIA L4, T4 and A100 GPUs.
- **Kernels and benchmarks:** individual kernel campaigns and coupled Driver benchmarks have produced quantitative results (see [Quantitative results](#quantitative-results)). Full qualification remains incomplete, with the known failures disclosed above.
- **Gen II (v5.0):** in development: reconstruction accuracy and admissibility, and the v5.0 architecture (field registry, named checkpoints, sealed runs with an independent verifier; see [Gen II](#gen-ii--accuracy-and-admissibility-in-development)).

---

## The ALADIN Lab

**Mihai Alexandru Bucurenciu (ALADIN)**: Founder and Principal Investigator. Final authorization of every campaign, freeze and release.

**AI research team**

| Member | Role |
|---|---|
| **Claude** (Anthropic) | Engineering lead for Driver v5.0: architecture, computational engineering, diagnostics and root-cause analysis; test campaigns, evidence bundles and technical documentation |
| **ChatGPT** (OpenAI) | Scientific review of physics and numerics: designs before they are frozen, results before they are accepted |
| **SuperGrok** (xAI) | Independent code and evidence review |
| **Perplexity** | Independent code and evidence review, including reproduction attempts |

Every review finding is reproduced on the code before anything is changed, and a finding that does not hold is answered with the evidence.

*The engineering leads. The reviewers challenge. The evidence decides. The Founder authorizes. Nature always wins.*

Research direction and scientific responsibility remain with the Founder.

---

## Author

**Mihai Alexandru Bucurenciu (Aladin)**
Independent Researcher in Computational Plasma Physics
Founder — ALADIN Plasma Cosmology
Lead Scientist — ALADIN Lab (AI-assisted research)
Creator and Developer — ALADIN Native-Cylindrical MHD Driver

**Research specializations**

* Computational Plasma Physics
* Computational Magnetohydrodynamics (MHD)
* Electromagnetic Plasma Dynamics
* Native-Cylindrical Numerical Methods
* GPU-Accelerated Scientific Computing
* Scientific Software Architecture
* Mathematical and Numerical Verification
* Scientific Reproducibility
* Open Science

[ORCID: 0009-0006-4457-557X](https://orcid.org/0009-0006-4457-557X) · [www.aladinplasmacosmology.com](https://www.aladinplasmacosmology.com) · [X: @AladinPlasma](https://x.com/AladinPlasma) · aladinibz@proton.me

Editor of the **ALADIN Plasma Cosmology Journal** and **Plasma Cosmology News**, published first on [aladinplasmacosmology.com](https://www.aladinplasmacosmology.com).

AI assistant team: Claude, ChatGPT, SuperGrok, Perplexity

*Classical Foundations. Modern Computation. Unbiased Exploration. Open Science.*

---

## Citation

Please cite the archived release you used. For the Driver:

```bibtex
@software{bucurenciu_aladin_driver_v402_2026,
  author    = {Bucurenciu, Mihai Alexandru},
  title     = {{ALADIN Native-Cylindrical MHD Driver v4.0.2}},
  year      = {2026},
  publisher = {Zenodo},
  version   = {4.0.2},
  doi       = {10.5281/zenodo.24654690},
  url       = {https://doi.org/10.5281/zenodo.24654690}
}
```

For the benchmark:

```bibtex
@misc{bucurenciu_farwall_benchmark_2026,
  author    = {Bucurenciu, Mihai Alexandru},
  title     = {{Aladin Z-Pinch Far-Wall Benchmark}},
  year      = {2026},
  publisher = {Zenodo},
  version   = {1.1},
  doi       = {10.5281/zenodo.24906944},
  url       = {https://doi.org/10.5281/zenodo.24906944}
}
```

Kernels, comparison campaigns and methodology records each have their own DOI: see the [Release Register](RELEASES.md). Machine-readable citation metadata is in [`CITATION.cff`](CITATION.cff).

**Mihai Alexandru Bucurenciu (Aladin)** · [ORCID 0009-0006-4457-557X](https://orcid.org/0009-0006-4457-557X) · [aladinplasmacosmology.com](https://www.aladinplasmacosmology.com) · aladinibz@proton.me
Archival releases, kernel verification reports and the CMP comparison campaigns on Zenodo.

Released under the [MIT License](LICENSE).
