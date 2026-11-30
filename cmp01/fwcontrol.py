"""FW-GROW-01 matched controls (plan item 4, amendment A2).  Runs the SAME configuration with eps > 0 (perturbed) and eps = 0 (control)
and samples both at IDENTICAL physical times (t = 0, 0.25, ..., t_end; the run is advanced segment by segment to each sample time), so
complex (m, k) coefficients can be subtracted radius by radius before any norm.  Stored raw: complex coefficients of v_r, v_phi, v_z per
radius, both runs, every sample time.  Reported: projected modal amplitude of (perturbed), (control), (perturbed - control); growth fits
(t >= 2) of perturbed and of perturbed - control; the control's own (m, k) leak.  Usage: python3 fwcontrol.py m wb eps nr nphi nz t_end"""
import numpy as np, sys, json, time, hashlib, importlib.util
spec = importlib.util.spec_from_file_location("fwrun", "/home/claude/cmp01/fwmode_run.py")
M, WB, EPS = int(sys.argv[1]), bool(int(sys.argv[2])), float(sys.argv[3]); NR, NPHI, NZ = (int(x) for x in sys.argv[4:7]); T_END = float(sys.argv[7])
sys.argv = ["fwmode_run.py", str(M), str(int(WB)), "0", str(NR), str(NPHI), str(NZ), str(T_END)]
F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)            # helpers only (its __main__ block does not run)
D = F.D; TS = np.round(np.arange(0.0, T_END + 1e-9, 0.25), 10)


def run(eps):
    F.EPS = eps
    c = D.Config(nr=NR, nphi=NPHI, nz=NZ, r_max=F.R, z_len=1.0, well_balanced=WB, r_outer_bc="wall", eglm="monitor", label=f"FW-CTRL m{M} wb{int(WB)} eps{eps:g}")
    d = D.Driver(c, F.ic_mode); C = []
    for t in TS:
        if t > 0: d.run(t_end=float(t))
        C.append(np.stack([F.coeff(d, cc) for cc in (1, 2, 3)]))
    st = [hashlib.sha256(np.ascontiguousarray(np.asarray(a)).tobytes()).hexdigest() for a in list(d.U) + list(d.B)]
    return np.array(C), float(d.t), int(d.step), st


def proj(C, d0):                      # projected v_r amplitude onto the reference profile (volume weights), per sample time
    G = d0.GE; g = d0.g; rr = G.r_centers[g:g + NR]; V = 0.5 * (G.r_faces[g + 1:g + NR + 1] ** 2 - G.r_faces[g:g + NR] ** 2); f = F.prof("vr", rr)
    return (C[:, 0, :] * (V * np.conj(f))[None, :]).sum(axis=1) / (V * np.abs(f) ** 2).sum()


if __name__ == "__main__":
    t0 = time.time(); Cp, tp, sp_, hp = run(EPS); Cc, tc, sc, hc = run(0.0)
    F.EPS = 0.0; d0 = D.Driver(D.Config(nr=NR, nphi=NPHI, nz=NZ, r_max=F.R, z_len=1.0, well_balanced=WB, r_outer_bc="wall", eglm="monitor"), F.ic_mode)
    Ap, Ac, Ad = proj(Cp, d0), proj(Cc, d0), proj(Cp - Cc, d0); sel = TS >= 2.0
    fit = lambda A: float(np.polyfit(TS[sel], np.log(np.abs(A[sel])), 1)[0])
    out = dict(m=M, well_balanced=WB, eps=EPS, grid=[NR, NPHI, NZ], t_end=T_END, samples=len(TS), steps_perturbed=sp_, steps_control=sc,
               growth_perturbed=fit(Ap), growth_subtracted=fit(Ad), reference=F.REF,
               rel_err_perturbed=(fit(Ap) - F.REF) / F.REF, rel_err_subtracted=(fit(Ad) - F.REF) / F.REF,
               control_leak_abs_max=float(np.abs(Ac).max()), control_leak_over_eps_end=float(abs(Ac[-1]) / EPS), control_coeff_abs_max_all_radii=float(np.abs(Cc).max()),
               final_state_sha256_perturbed=hp, final_state_sha256_control=hc, wall_s=time.time() - t0)
    tag = f"m{M}_wb{int(WB)}_eps{EPS:g}_nr{NR}"
    np.savez(f"/home/claude/cmp01/fwctrl_coeffs_{tag}.npz", t=TS, perturbed=Cp, control=Cc)
    json.dump(out, open(f"/home/claude/cmp01/fwctrl_{tag}.json", "w"), indent=1); print(json.dumps(out), flush=True)
