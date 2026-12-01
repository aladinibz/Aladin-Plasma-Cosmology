# CMP-01 Part B — Native-cylindrical electromagnetic architecture: ALADIN v4.0.2 vs Athena++
**PROTOCOL v1.0 — FROZEN 1 December 2026 (on publication of this package; SHA256SUMS.txt lists every file).**
Release candidates rc1 (695397dc…) and rc2 (70fcb2c1…) were reviewed by ChatGPT (88/88 and 91/91 hashes verified) and corrected per F8 and F9; both are preserved.
Author: Mihai Alexandru Bucurenciu (ALADIN Plasma Cosmology, ORCID 0009-0006-4457-557X) · AI assistant Team: SuperGrok, Claude, ChatGPT
This v1.0 = draft v0.3 (body below, unchanged) + amendments v0.4, v0.4.1, v0.4.2 (below, unchanged) + section F (freeze clarifications).
Where an amendment and the v0.3 body differ, the amendment governs.  Drafts v0.1 - v0.4 are preserved in protocol/drafts/.
Scoring is prospective after DISCLOSED exploratory testing (smoke previews, protocol-grid exposures: records/), not a blind comparison.

---
# CMP-01 Part B — Native-cylindrical electromagnetic architecture: ALADIN v4.0.2 vs Athena++
**DRAFT v0.3 — 30 November 2026 — NOT FROZEN.  Supersedes v0.1, v0.2 (kept).  Scope approved by the Founder and ChatGPT (30 Nov, 22:44).**
Author: Mihai Alexandru Bucurenciu (ALADIN) · AI assistant Team: SuperGrok, Claude, ChatGPT
**Disclosure (fairness 10):** Part B was written and expanded after Part A results at the coarse and medium levels were seen; Part A is
unchanged by it.  Codes: ALADIN v4.0.2 (10.5281/zenodo.24654690) and Athena++ 1395e2f5 (best = WENO-Z+RK3, baseline = PLM+VL2, QUAL-01),
unmodified (fairness 8: every ALADIN operator named below is in the v4.0.2 manifest: uct_curl v1.6, residual_v01, uct_emf_v02, prim, hlld).
Frozen and hashed before any scored Part B run; every result published.  All references are exact analytic expressions.

## 1. Analytic fields (all from an exact vector potential A, so B = ∇×A is divergence-free; J = ∇×B and J×B exact closed forms)
| ID | A (cylindrical) | B | J | J×B | through the axis |
|---|---|---|---|---|---|
| F-LQ | A_φ = J₁(kr)/k, A_z = J₀(kr)/k, k = j₁,₁ = 3.8317059702075125 | B_z = J₀(kr), B_φ = J₁(kr) | kB | 0 (force-free) | m = 0 |
| F-ZU | A_z = −r²/4 | B_φ = r/2 | J_z = 1 | F_r = −r/2 | m = 0 |
| F-ZP | A_z = −(r²/4 − r⁴/8 + r⁶/36) | B_φ = r/2 − r³/2 + r⁵/6 | J_z = (1 − r²)² | F_r = −J_z B_φ | m = 0 |
| F-B1 | A_z = J₁(kr) cos φ | B_r = −J₁/r sin φ, B_φ = −k J₁′ cos φ | J_z = k² J₁ cos φ | nonzero | **m = 1** (crosses r = 0) |
| F-B2 | A_z = J₂(kr) cos 2φ | as F-B1 with m = 2 | J_z = k² J₂ cos 2φ | nonzero | **m = 2** |
| F-B3 | A_z = J₃(kr) cos 3φ | as F-B1 with m = 3 | J_z = k² J₃ cos 3φ | nonzero | **m = 3** |
| F-B4 | A_z = J₄(kr) cos 4φ | as F-B1 with m = 4 | J_z = k² J₄ cos 4φ | nonzero | **m = 4** |
| F-B1z | A_z = J₁(kr) cos φ cos 2πz | 3-D | 3-D (J_r, J_φ, J_z all nonzero) | nonzero | **m = 1, 3-D** |
(F-B1 … F-B4: the exact Bessel eigenmode family of ALADIN AXJ-01 / CURL-08; complete azimuthal coverage m = 0 (F-LQ, F-ZU, F-ZP) through
m = 4, plus the 3-D m = 1 field F-B1z.  Founder / ChatGPT correction, 30 Nov 22:48: no azimuthal mode omitted without scientific justification.)  Exact closed forms derived by hand from A with standard Bessel identities (SymPy is not available in the build environment;
disclosed) and frozen in partB_fields.py (hashed); self-test: B vs finite-difference curl of A, J vs finite-difference curl of B, ∇·B by
finite differences, all 8 fields agree to ≤ 6.6e-10 relative (the finite-difference truncation level): PASS.
**Initialisation (fairness 2, 3):** each code's faces = its own discrete curl of the exact POINT values of A at the edge MIDPOINTS (not edge integrals; the same rule in both codes), written on every face including
ghosts (ALADIN as LUND-01; Athena++ lundquist.cpp generalised to the fields above).  Domain: ALADIN cylinder r ≤ 1, boundary 'fixed' = ghosts
hold the exact field; Athena++ box [−1, 1]² × [0, 1], x/y ghosts hold the exact field, z periodic (fairness 7: the boundary geometry differs;
influence measured by repeating the finest Athena++ level on [−1.25, 1.25]² at the SAME h (nx = 2.5/h = 320) and reporting the change).

## 2. Levels (cell size h at r = 1)
h = 1/16, 1/32, 1/64, 1/128.  ALADIN nr = 1/h; nphi = 2π/h rounded down to a multiple of 16 (96, 192, 400, 800) for non-axisymmetric fields (m = 4 at h = 1/16: 24 cells per azimuthal
wavelength at r = 1),
nphi = 8 for axisymmetric fields (F-LQ, F-ZU, F-ZP; as LUND-01 — a native-cylindrical option Athena++ does not have, reported under cost);
nz = 4 (z-independent fields), nz = 1/h (F-B1z).  Athena++ nx = ny = 2/h (32 … 256), nz as ALADIN.
**Fairness 6:** published LUND-01 values are NOT reused as scores; every number is re-measured under these definitions (LUND-01 used
nphi = 2nr for part J); agreement with LUND-01 is reported as a consistency check.

## 3. Measurements
Regions: GLOBAL = cells with centre r ≤ 1; NEAR-AXIS (fixed) = centre r ≤ 0.25; AXIS RING (shrinking) = centre r < h.  **Fairness 1:** a cell
belongs to a region by its centre; weight = its full volume (ALADIN r dr dφ dz, Athena++ dx dy dz); no partial-cell weights.  Every norm is
reported per region: L1 = Σ|e|w/Σw, L2 = sqrt(Σe²w/Σw) (volume-weighted root-mean-square) and Linf = max|e|, both ABSOLUTE and NORMALISED (divided by the same norm of the exact
quantity over the same region, each quantity normalised by ITS OWN exact norm: for the Bessel modes A_z and J_z vanish like r^m but the
transverse B_r, B_φ like r^(m−1), so a single normalisation would be wrong).  Zero exact references (F-LQ: J×B = 0) are normalised by the
characteristic scale ‖J_exact‖·‖B_exact‖ of the same region and norm (the exact force is zero, its natural scale is not).  **Absolute floor (fairness 5):** values below 1e-13 × S count as round-off and tie with each other, where S = max|reference| of that
quantity, or, for an identically zero quantity or vector component (F-LQ J×B; J_r, J_φ of 2-D fields; B_z of F-ZU, F-ZP, F-B1…F-B4),
its characteristic scale (‖J_exact‖‖B_exact‖ for forces, ‖J_exact‖ for currents, ‖B_exact‖ for fields; same region and norm).
**Axis-ring sampling (documented):** the ring cells differ by construction — ALADIN: the nphi wedge cells of the first radial ring,
centres at r = h/2, all azimuths; Athena++ (even nx): the 4 cells around the axis per z-layer, centres at r = h/√2.  Both are reported
with their cell counts; the fixed NEAR-AXIS region (r ≤ 0.25) is the like-for-like comparison.
| ID | What is measured (vs exact) | Fields |
|---|---|---|
| **B-AMP** Ampère current | J_h (cell centre; ALADIN uct_curl = the Driver's J; Athena++ CT edge currents averaged to the centre — **fairness 4**: ALADIN's is a production operator of the Driver (Hall/resistive/J×B), Athena++'s is its CT edge current used by its non-ideal EMFs, averaged by the harness) minus J_exact, all three components; observed order.  F-LQ also: discrete identity J_h − k B_h (reported, not scored) | all eight |
| **B-JXB** Lorentz force | J_h × B_h (B_h = the code's own face-to-centre average) minus (J×B)_exact | all eight |
| **B-AXIS** (primary, scored) | the AXIS RING and NEAR-AXIS rows of B-AMP and B-JXB, plus the near-axis rows of B-LQ and B-ZP | F-B1 … F-B4, F-B1z (m = 1 … 4 through r = 0), F-LQ, F-ZU, F-ZP (m = 0) |
| **B-BESSEL** | F-LQ: B_z, B_φ cell-centre profiles vs J₀, J₁ (L1, Linf per region) at t = 0 and t = 10; first zero of B_z on ONE physical ray for both codes, φ = 0 (the +x axis), z = centre of the first axial cell: ALADIN averages its two
  azimuthal cells adjacent to φ = 0 (φ_c = ±Δφ/2), Athena++ its two rows adjacent to y = 0 (y_c = ±h/2); the zero is the linear interpolation
  between the two consecutive radial centres where that average changes sign; reference j₀,₁/j₁,₁ = 0.62760...; F-B1 … F-B4 profiles likewise (B_r, B_φ vs their exact expressions) | F-LQ, F-B1 … F-B4 |
| **B-LQ** equilibrium | static to t = 10 (well-balanced ON/OFF; best/baseline): LUND-01 drift (B_φ, B_z, p), max\|v\|, kinetic energy, magnetic-energy drift,
  total mass and energy change per region (the boundaries hold the exact state, so a change of a total includes the flux through the held
  boundary; it is reported as the measured change, not as a conservation claim); t = 0 (representation) and t = 10 (evolution) separated (fairness 3) | F-LQ |
| **B-ZP** equilibrium | far-wall Z-pinch (Part A equilibrium, eps = 0) static to t = 15 at the Part A ladder (h = 1/8, 1/16, 1/32): max\|v\|, max\|ρ − 1\|, drift of B_φ and p, kinetic energy, mass and energy change, discrete force-balance residual at t = 0 (−∇p_h + J_h × B_h), per region | Part A equilibrium |
| **B-CT** | ∇·B (common definition: max\|∇·B\| · h / max\|B\| from the face fields) at t = 0 and max over evolution, for every Part A and Part B run; Part A kink/sausage histories are CT evidence for that evolution problem only, not a universal certification | all |
| **B-COST** | active cells, steps, wall time, memory, hardware; cell economy and runtime reported separately (CPU/GPU never ranked against each other) | all |
| **B-REC** | ALADIN: Part A REC-01 (Founder's Colab) and BUG-01/01b state-level reruns; strict bitwise identity and numerical agreement reported as different things | — |

## 4. Scoring
Per measure, region, level, configuration: value and observed order; more accurate = smaller; within a factor 1.10, or both below the
absolute floor = tie.  No overall winner; losses published with wins.  The axis rows are scored like every other row (B-AXIS is not a
capability claim); in addition, the capability record states that Athena++ cylindrical coordinates with a polar axis in x1 are FATAL at the
frozen commit (Phase 0), so only Athena++ Cartesian enters the scored axis comparison.

## 5. Runs and cost
B-AMP, B-JXB, B-BESSEL (t = 0), B-AXIS: initial-field evaluations only — 8 fields × 4 levels × 2 codes = 64 evaluations; largest
ALADIN 128 × 800 × 128 (F-B1z) ≈ 13 M cells, Athena++ 256² × 128 ≈ 8.4 M cells; minutes each on CPU, no time stepping, no GPU.
Harness compatibility: F-B3, F-B4 use the same A_z = J_m(kr) cos mφ code path as F-B1, F-B2 (only m changes).  Memory: the ALADIN
  evaluations call the Driver's uct_curl kernel directly on the face arrays (no full Driver workspace): 6 arrays of 13.1 M cells ≈ 0.7 GB at
  the largest case; Athena++ 256² × 128 full code ≈ 2–4 GB (measured and reported); a high-RAM Colab CPU covers both.  B-LQ: ALADIN 2 configs × 4 levels (CPU,
nphi = 8), Athena++ 2 × 4 (CPU, 256² × 4 to t = 10 ≈ 2–3 h per run).  B-ZP: ALADIN 2 × 3 (h = 1/32 on GPU ≈ 1 h), Athena++ 2 × 3 (CPU).
Harness tests only on non-protocol grids before the freeze.

## 6. Before freeze
partB_fields.py with self-test [DONE: PASS]; ALADIN harness (faces from A on every face,
uct_curl, measures); Athena++ problem file generalised (field = lq | zu | zp | b1 | b2 | b3 | b4 | b1z) + history outputs; shared analysis; smoke on
non-protocol grids; Grok + ChatGPT review; hash, GitHub, Zenodo.  Not in Part B (next round): HLLD shocks, GLM, Hall, resistive, EMF and
geometric-source operator comparisons.  Not claimable for v4.0.2: GYRO (uncoupled), AIL (not in v4.0.2), LIM-02 (separate project).
Architectural appendix (verified, not scored): G₂ diagnostics, diagnostic managers, OpenScienceManager / evidence infrastructure.

## v0.4 amendments (30 Nov, after PARTB-SMOKE-01 on non-protocol grids; v0.3 preserved unchanged)
1. **Scored ALADIN path = production.** The axis Br face (r = 0, zero area) holds the value of the Driver's CT axis closure
   (uct_emf v02.1 close_axis), exactly as in every time step, not the exact limit.  Founder decision 30 Nov.
2. **AXIS-BR-01 (disclosed weakness, v4.0.2 frozen).** On that path the m = 1 axis-ring J_z converges at order ~0.9 (F-B1 ring0 Linf
   1.08e-1, 6.49e-2, 3.39e-2 at nr 16, 32, 64); the closure is second order in Br (as documented) but the uct_curl axis-ring stencil
   differentiates it over one cell.  With the exact axis face (the AXJ-01 / CURL-08 condition) the same operator is third order
   (2.58e-2, 3.30e-3, 4.15e-4).  For F-B1 and F-B1z the exact-axis-face row is reported as an UNSCORED diagnostic
   (diag_exact_axis_face) together with the closure error.  m = 0, 2, 3, 4 are unaffected (closure value exactly 0 / regular).
   Candidate v5.0 fix: higher-order closure.  Not fixed in v4.0.2.
3. **Analytically zero references.** A reference with max|exact| <= 1e-12 x its characteristic scale (F-LQ J x B evaluated in
   floating point) is treated as identically zero and normalised by the characteristic scale (section 3).
4. **F-LQ discrete identity** |J_h - k B_h| (J_phi, J_z) is reported per LUND-01 (not scored); smoke: 1.454e-2 / 3.614e-3 at nr 16 / 32
   with nphi = 2nr vs published 1.58e-2 / 3.95e-3 (definitions differ in detail; same order 2.0).
5. **Measurement paths (fairness 4), final.**  ALADIN: faces by the production CT update (uct_emf_v02.ct_update, incl. axis closure);
   J = uct_curl v1.6 (run_curl); J x B = uct_emf_v02.lorentz_force -- all production Driver operators, nothing harness-made but the
   face-to-centre B average.  Athena++: faces by CT curl of edge A in partb.cpp (supersedes lundquist.cpp for Part B, which is preserved);
   J = Athena++'s own FieldDiffusion::CalcCurrent edge currents (buffers allocated with eta_ohm = 1e-30, no step taken), averaged
   edge -> centre by the harness; J x B = harness cross product (Athena++ has no cell-centred J x B operator).  Cross-check: CalcCurrent
   vs an independent copy of the stencil <= 3.6e-15.
6. **Normalisation v0.4.**  Zero test non-circular (region max|exact| <= 1e-12 x the GLOBAL characteristic scale).  AXIS-RING rows are
   normalised by the NEAR-AXIS denominator of the same quantity, component and norm (ring exact norms vanish like r^m or by sampling).
   ZERO-01 (48 rows, both codes): every analytically zero quantity is covered: PASS.
7. **Pending reviewer decision:** ring rows whose exact reference is zero by sampling symmetry in one code (Athena++ F-B2 ring: its 4
   cells lie on the nodal lines of cos 2phi) -- proposed REPORTED, not scored.
8. **Evidence preserved:** draft-1 harness files, the erroneous F-LQ normalisation (PARTB_SMOKE01_LQ_normalisation_ERROR.json),
   AXISBR01_record.txt (full precision, kernel-level mechanism check), PARTB_SMOKE01/02 records with the protocol-grid overlap list.

## v0.4.1 (reviewer decision 30 Nov 23:11 -- conditional approval; all text above preserved)
9. **Sampling-degeneracy rule (replaces item 7's proposal; one criterion for every field, mode, component, region and code).**  A row
   (quantity or component, region, code) is NON-DISCRIMINATING when its exact reference is zero on every cell that code samples in the
   region (zero test of item 6) while the same quantity/component is not zero over that code's GLOBAL region (so it is not analytically
   zero).  Such rows are kept raw, flagged sampling_degenerate, and UNSCORED; a pairwise comparison is unscored if the row is degenerate
   for either code.  Analytically zero quantities (spurious-generation measures) stay scored.  No field is excluded: e.g. Athena++
   F-B2 ring keeps B_r scored while J_z, B_phi, F_r, F_phi, |J|, |F| are degenerate; F-B4 ring: B_r, F_phi degenerate.  ZERO-01 rerun:
   PASS, the degenerate set equals exactly the non-analytic zeros (48 rows).
10. **Both normalisations preserved.**  Every row carries norm (v0.4: own norm / characteristic; ring by the NEAR-AXIS denominator)
    and norm_own (draft-1 metric: own exact norm of the same region; NaN where that is zero).
11. **Disclosure.**  Items 6, 7, 9, 10 (normalisation and degeneracy rules) were decided AFTER the disclosed h = 1/24 smoke preview of
    both codes and after pre-freeze exposure of protocol grids (PARTB_SMOKE02 section 5).  Part B is therefore prospective scoring after
    disclosed exploratory testing, not a fully blind comparison.
12. **MEM-01** launcher fails immediately on extraction, checkout, build or probe errors; Athena++ solver subprocess peak RSS is recorded
    separately (os.wait4 on the solver), with the Python harness peak and their sum (upper bound on the simultaneous peak).

## v0.4.2 (1 Dec 2026, evolution harnesses B-LQ / B-ZP built; all text above preserved)
13. **MEM-01 (executed, PASS):** ALADIN 13.1 M cells 7.88 GB; Athena++ 8.4 M cells 6.55 GB; enlarged 13.1 M cells 10.10 GB (solver peaks;
    Colab CPU High-RAM 50 GB).  Largest grids run on High-RAM.  Labelling erratum (Python column = max(python, solver)) in MEM01_record.txt.
14. **B-LQ / B-ZP implementation (partB_eq_measure.py shared; partB_eq_aladin.py; partB_eq_athena.py).**  States at t = 0, after the
    first step, and at t_end.  The "discrete force-balance residual (-grad p_h + J_h x B_h)" of section 3 is measured as each code's OWN
    discrete residual: |(rho v)(after step 1) - (rho v)(t = 0)| / dt_1 (the momentum update its scheme actually applies to the initial
    state), L1 and Linf per region -- not a harness reconstruction of grad p and J x B.  With well-balancing ON, ALADIN subtracts the
    discrete residual of the initial state by construction, so its residual and drift are round-off by design: reported as the measured
    value of the well-balanced scheme (a capability Athena++ does not offer), and the WB-OFF rows are the scheme-to-scheme comparison.
    Regions: B-LQ GLOBAL r <= 1, NEAR-AXIS r <= 0.25, AXIS-RING r < h; B-ZP WHOLE r <= 3, CORE r <= 1, NEAR-AXIS, AXIS-RING.
    Drift (LUND-01 definition) sum|X(t_end) - X(0)| w / sum|X(0)| w for B_phi, B_z, p on cell-centre values (face averages for B);
    max|v|, kinetic and magnetic energy, mass and total energy (one definition: p/(gamma-1) + rho v^2/2 + B^2/2) and their change,
    max|rho - 1|; F-LQ additionally B and p vs the exact Bessel field at t = 0 and t = 10, and the B_z first zero at t = 0 and t = 10.
    Time series every step: max|v|, div B, kinetic energy (ALADIN: r <= R region; Athena++: whole box, from its history file).
15. **Settings.**  ALADIN: CFL 0.4 (Part A / LUND-01), WB ON and OFF; B-LQ initial state = the B-AMP production-CT state (nphi = 8, nz = 4,
    'fixed'); B-ZP = Part A equilibrium and grids (eps = 0, 'wall').  Athena++: CFL 0.3, best and baseline, no eta_ohm in time-stepping runs
    (partb.cpp v2: CalcCurrent optional; the t = 0 evaluation still requires it and checks it); B-ZP binary farwall_pb.cpp = farwall_v03.cpp
    unchanged + the same state dump (Part A file untouched).  Dump format v2 (adds calc flag and time).  partb.cpp v1 (a0f9cfab, used by
    MEM-01 and SMOKE-02) preserved in superseded/; the change does not touch the t = 0 field, current or dump values.
16. **Smoke (PARTB-SMOKE-03, non-protocol grids, t_end = 1, tagged _SMOKE):** both harnesses run end to end in both codes; recorded with the
    values in PARTB_SMOKE03_record.txt (a side-by-side preview at h = 1/12 and 1/4, disclosed).


## F. Freeze clarifications (reviewer requirements, 1 Dec 2026)
F1. **Shared measurements.**  Both codes are measured by the SAME Python code: partB_measure.py (t = 0 rows) and partB_eq_measure.py
    (B-LQ, B-ZP).  A cell belongs to a region by its centre; its weight is its full volume: ALADIN (1/2)(r_+^2 - r_-^2) dphi dz (exact
    annular wedge), Athena++ dx dy dz.  Vector components are compared in cylindrical (r, phi, z) at each cell centre (Athena++ Cartesian
    values rotated by the harness); vector magnitudes are rotation-invariant.  Cell-centre B = the code's own face-to-centre average.
F2. **Momentum residual (B-LQ, B-ZP).**  It is the EFFECTIVE DISCRETE MOMENTUM-UPDATE residual of ONE complete time step from the initial
    state: |(rho v)(after step 1) - (rho v)(t = 0)| / dt_1, i.e. the step-averaged MOMENTUM-DENSITY RATE (effective force density, units of
    force per volume) the scheme applies, including every stage
    of its integrator (ALADIN: SSP-RK3, Shu-Osher, 3 stages, MOOD-style recovery if triggered -- recorded in the Driver's events;
    Athena++: RK3 (best) or VL2 (baseline)), its reconstruction, Riemann solver, CT and source terms, and -- for ALADIN WB ON -- the
    subtraction of the initial discrete residual R_eq in every stage (residual_v01), which makes it zero up to round-off by construction.
    It equals the instantaneous discrete residual plus O(dt) and is reported with dt_1.  It is not a harness reconstruction of grad p or J x B.
F3. **Boundary conditions and their influence.**  ALADIN B-LQ: outer 'fixed' (ghost cells and faces held at the initial DISCRETE state);
    ALADIN B-ZP: 'wall' at r = 3 (Part A); axis by the Driver's own fill; z periodic.  Athena++: x/y ghost cells and faces held at the
    EXACT state (partb.cpp, farwall_pb.cpp), z periodic; its box corners (r > 1 for B-LQ, r > 3 for B-ZP) evolve but are outside every
    region.  Consequences, stated: (i) a held boundary injects or removes mass and energy, so a change of a regional total is the measured
    change including boundary flux, never a conservation claim; (ii) at t = 0 the boundary influence on Athena++ is quantified by the
    enlarged-domain evaluation ([-1.25, 1.25]^2 at h = 1/128, all 8 fields, reported, not scored); (iii) for the evolution runs the
    boundary influence is NOT separately quantified (no extra runs: no scope expansion) -- reported as a limitation; the NEAR-AXIS and
    AXIS-RING rows are the least boundary-affected comparisons at early times, but NOT insulated from the outer boundary over long
    integrations: waves launched at a held or reflecting boundary cross the domain (fast speed ~ 1.6, so ~ 0.6 time units for r = 1 and
    ~ 2 for r = 3) many times before t = 10 or t = 15, so near-axis evolution rows include boundary effects.
F4. **Freeze integrity.**  SHA256SUMS.txt covers: this protocol and all drafts; every harness, measurement, run-plan and scoring script;
    the Athena++ problem files (partb.cpp v2, farwall_pb.cpp) and the commit (1395e2f543f4368d448cb1a2cf92ba1f910e3416); the analytic
    references (partB_fields.py; aladin_farwall.py, oracle_fw_cheb.py, oracle_cheb_pinch.py, farwall_mode_m0.tab, identical to CMP01 v1.0);
    the ALADIN v4.0.2 Driver tree used (the Driver verifies its own kernel hashes at load); every exploratory record, superseded file and
    failure.  No scored run before the publication of this package.
F5. **Run list (partB_runplan.py, data):** 72 t = 0 evaluations (8 fields x 4 levels x 2 codes + 8 Athena++ enlarged-domain, the last
    UNSCORED); B-LQ 16 runs (ALADIN WB on/off x nr 16, 32, 64, 128; Athena++ best/baseline x nx 32 ... 256), t = 10; B-ZP 12 runs (ALADIN
    WB on/off x 24x48x8, 48x96x16, 96x192x32; Athena++ best/baseline x 48^2x8, 96^2x16, 192^2x32), t = 15.  Hardware: t = 0 on Colab CPU
    High-RAM; B-LQ CPU; B-ZP ALADIN finest level on GPU (backend CuPy, same code), the rest CPU.  Wall time / hardware recorded (B-COST),
    never ranked across CPU / GPU.
F6. **Scoring (partB_score.py).**  Factor 1.10 tie; absolute floors (t = 0: 1e-13 S per row; equilibrium: 1e-13); sampling-degenerate rows
    unscored; diagnostics never scored.  Pairings: best (ALADIN WB vs Athena++ WENO-Z+RK3), baseline (WB off vs PLM+VL2), scheme (WB off
    vs WENO-Z+RK3).  Tallies per family and pairing; NO overall winner.  No acceptance thresholds are moved; Part B has no pass/fail
    thresholds beyond these comparison rules.
F7. **Out of scope (unchanged):** HLLD shocks, GLM, Hall, resistive, EMF and geometric-source comparisons (next round); GYRO, AIL, LIM-02
    not claimed for v4.0.2.  v4.0.2 is not modified; AXIS-BR-01 is a documented v5.0 target.
F8. **Review corrections to rc1 (ChatGPT, 1 Dec 18:19; harness and wording only, no physics, threshold or run change).**  partB_score.py:
    (a) observed orders are now computed (log2 of consecutive-level ratios, per code and row) and reported; (b) any missing result group
    or nonfinite value marks the outputs INCOMPLETE and exits with status 2 -- an incomplete campaign cannot be presented as final;
    (c) nonfinite values (inf, nan) are rejected explicitly; (d) equilibrium results are selected by their EXACT frozen configuration name
    and their recorded grid / CFL / configuration are checked (mismatch = stop).  F2 wording: "momentum-density rate (effective force
    density)" replaces "acceleration".  F3: near-axis evolution rows are not insulated from the boundary over long times.  The corrected
    scorer was exercised on scratch data built from smoke results (non-protocol), including a deliberate config mismatch, a deliberate inf and
    an incomplete set: all three are caught.  rc1 files: records/superseded/ (protocol rc1, scorer rc1, package rc1 zip).
F9. **Second review correction (ChatGPT, 1 Dec 18:23; scorer completeness only).**  Every REQUIRED region (t = 0: GLOBAL, NEAR_AXIS,
    AXIS_RING; B-LQ: the same; B-ZP: WHOLE, CORE, NEAR_AXIS, AXIS_RING) and every required key and measurement must be present inside
    every result file; an absent region, key or value is a MISSING row and makes the score INCOMPLETE (exit 2).  The only inapplicable
    value allowed is drift_Bz of B-ZP (B_z = 0 identically: the relative drift is undefined).  Tested on scratch data with a deleted region
    and a deleted value: both caught (51 = 48 expected-missing groups + 3 planted).  rc2 (package 70fcb2c1…) preserved in records/superseded/.
