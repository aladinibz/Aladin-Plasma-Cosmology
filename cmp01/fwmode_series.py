"""FW-GROW-01 POST-PROCESSING / CFL tool (copy of fwmode_run.py; the campaign file is untouched).  Adds: argv[8] = CFL (default 0.4),
full (t, A) series saved, original fit reproduced (must equal the campaign value bit for bit at CFL 0.4), deduplicated fit, fit residuals.
Original header follows.
CMP-01 FW-GROW-01 (development run, NOT a competition run): eigenmode-initialised far-wall pinch in ALADIN v4.0.2 (frozen tree).
Tests before the freeze: (1) div B of the perturbed initial state; (2) initial mode purity (other Fourier modes, and radial shape inside the
(m, k) mode); (3) growth rate with and without well-balancing vs the accepted references; (4) amplitude linearity (eps and eps/10).
Initial state: rho, p, v from farwall_modes.npz (sha256 in FWMODES_SHA256SUMS.txt); B1 = curl A, A = xi x B0 (xi = v / sigma), put on the
faces by the driver's own CT update (as AXM-01), so the discrete div B of the initial state is that of a discrete curl.
Usage: python3 fwmode_run.py m wb eps nr nphi nz t_end"""
import numpy as np, sys, json, time, copy, hashlib
sys.path.insert(0, "/home/claude/drv_dev"); sys.path.insert(0, "/home/claude/drv_dev/managers"); sys.path.insert(0, "/home/claude/cmp01")
import aladin_driver_v40 as D
import initial_conditions as IC
from aladin_farwall import ic_farwall
from oracle_fw_cheb import farwall

M, WB, EPS = int(sys.argv[1]), bool(int(sys.argv[2])), float(sys.argv[3]); NR, NPHI, NZ = (int(x) for x in sys.argv[4:7]); T_END = float(sys.argv[7]); CFL = float(sys.argv[8]) if len(sys.argv) > 8 else 0.4
R, K = 3.0, 2 * np.pi; REF = {0: 0.190456, 1: 0.376338}[M]; T_FIT = (2.0, T_END)
Z = np.load("/home/claude/cmp01/farwall_modes.npz"); SIG = complex(Z[f"m{M}_sigma"]); eqf = farwall(1.0)
PAR = dict(rho=(-1) ** M, p=(-1) ** M, vz=(-1) ** M, Bz=(-1) ** M, vr=(-1) ** (M + 1), vp=(-1) ** (M + 1), Br=(-1) ** (M + 1), Bp=(-1) ** (M + 1))


def prof(n, r):                       # complex profile at radii r (parity extension to r < 0 for the axis ghosts)
    x = Z["m0_rf"] if (M == 0 and n in ("vr", "Br")) else Z[f"m{M}_rc"]; f = Z[f"m{M}_{n}"]
    if M == 0 and n in ("vr", "Br"): pass
    else: x = np.concatenate([[0.0], x]); f = np.concatenate([[f[0] if PAR[n] > 0 else 0.0], f])
    ra = np.clip(np.abs(r), 0, R); val = np.interp(ra, x, f.real) + 1j * np.interp(ra, x, f.imag)
    return np.where(r < 0, PAR[n] * val, val)


def ic_mode(d):
    base = ic_farwall(1.0)(d); G = d.GE; rc, rf = G.r_centers, G.r_faces
    ph = lambda phi, z: np.exp(1j * (M * phi[None, :, None] + K * z[None, None, :]))
    cell = lambda n: np.real(prof(n, rc)[:, None, None] * ph(G.phi_c, G.z_c))
    rho = 1 + EPS * cell("rho"); p = eqf["p"](np.abs(rc))[:, None, None] + EPS * cell("p")
    vr, vp, vz = EPS * cell("vr"), EPS * cell("vp"), EPS * cell("vz")
    b = lambda r: np.sign(r) * eqf["b"](np.abs(r))
    Ar = np.real((-(b(rc)) * prof("vz", rc) / SIG)[:, None, None] * ph(G.phi_f, G.z_f)) * EPS
    Az = np.real((b(rf) * prof("vr", rf) / SIG)[:, None, None] * ph(G.phi_f, G.z_c)) * EPS
    B = [x.copy() for x in base["B"]]; Gh = copy.copy(G); Gh.xp = np
    d.E.ct_update(Gh, *B, np.ascontiguousarray(-Ar), np.zeros(G.shape("Ephi")), np.ascontiguousarray(-Az), 1.0, backend="cpu")
    out = dict(base); out.update(U=IC._conserved(d, rho, vr, vp, vz, p, B), B=B); return out


def coeff(d, c):                     # (m, k) Fourier coefficient of v_c (c = 1, 2, 3) per radius
    G = d.GE; g = d.g; U = [np.asarray(x) for x in d.U]; v = (U[c] / U[0])[g:g + NR, g:g + NPHI, g:g + NZ]
    w = np.exp(-1j * (M * G.phi_c[g:g + NPHI][None, :, None] + K * G.z_c[g:g + NZ][None, None, :])); return (v * w).sum(axis=(1, 2)) / (NPHI * NZ)


def diag(d):
    G = d.GE; g = d.g; rr = G.r_centers[g:g + NR]; V = 0.5 * (G.r_faces[g + 1:g + NR + 1] ** 2 - G.r_faces[g:g + NR] ** 2)
    a = coeff(d, 1); f = prof("vr", rr); A = complex((V * a * np.conj(f)).sum() / (V * np.abs(f) ** 2).sum())
    shape = 1 - abs((V * a * np.conj(f)).sum()) ** 2 / ((V * np.abs(a) ** 2).sum() * (V * np.abs(f) ** 2).sum())
    U = [np.asarray(x)[g:g + NR, g:g + NPHI, g:g + NZ] for x in d.U]; tot = inm = 0.0; n = int(round(K / (2 * np.pi)))
    for c in (1, 2, 3):
        F = np.fft.fft2(U[c] / U[0], axes=(1, 2)); e = ((np.abs(F) ** 2) * V[:, None, None]).sum(axis=0); tot += e.sum()
        inm += e[M % NPHI, n % NZ] + e[-M % NPHI, -n % NZ]
    return A, float(shape), float(1 - inm / tot) if tot > 0 else float("nan")


if __name__ == "__main__":
    c = D.Config(nr=NR, nphi=NPHI, nz=NZ, r_max=R, z_len=1.0, well_balanced=WB, cfl=CFL, r_outer_bc="wall", eglm="monitor",
                 label=f"FW-GROW-01 m{M} wb{int(WB)} eps{EPS:g}")
    t0 = time.time(); d = D.Driver(c, ic_mode); tot0 = d.totals(); A0, sh0, fo0 = diag(d)
    ts, As = [0.0], [A0]; dts = []
    def rec(dd, r):
        dts.append(float(dd.t))
        if dd.step % 5 == 0: A, _, _ = diag(dd); ts.append(dd.t); As.append(A)
    d.run(t_end=T_END, on_step=rec); A1, sh1, fo1 = diag(d); ts.append(d.t); As.append(A1); tot1 = d.totals()
    ts = np.array(ts); As = np.array(As); y = np.log(np.abs(As))
    def fit(tt, yy):
        sel = tt >= T_FIT[0]; c = np.polyfit(tt[sel], yy[sel], 1); res = yy[sel] - np.polyval(c, tt[sel])
        return float(c[0]), int(sel.sum()), float(np.sqrt(np.mean(res ** 2))), float(np.abs(res).max())
    keep = np.concatenate([[True], np.diff(ts) > 0])                 # drop exact duplicate samples (same t)
    g0, n0, rms0, mx0 = fit(ts, y); g1, n1, rms1, mx1 = fit(ts[keep], y[keep])
    out = dict(m=M, well_balanced=WB, eps=EPS, grid=[NR, NPHI, NZ], cfl=CFL, t_end=float(d.t), steps=int(d.step), fit_window=list(T_FIT), reference=REF,
               original=dict(growth=g0, growth_hex=g0.hex(), samples=n0, resid_rms=rms0, resid_max=mx0, rel_err=(g0 - REF) / REF),
               dedup=dict(growth=g1, growth_hex=g1.hex(), samples=n1, resid_rms=rms1, resid_max=mx1, rel_err=(g1 - REF) / REF),
               diff_abs=g1 - g0, diff_rel=(g1 - g0) / g0, duplicates_removed=int((~keep).sum()),
               divB_t0=float(tot0["divB_norm"]), divB_end=float(tot1["divB_norm"]), wall_s=time.time() - t0,
               amp_end_over_eps=float(abs(As[-1]) / EPS), amp_end_over_eps_hex=float(abs(As[-1]) / EPS).hex(),
               final_state_sha256=[hashlib.sha256(np.ascontiguousarray(np.asarray(a)).tobytes()).hexdigest() for a in list(d.U) + list(d.B)],
               time_history_sha256=hashlib.sha256(np.array(dts).tobytes()).hexdigest(), n_steps_recorded=len(dts))
    tag = f"m{M}_wb{int(WB)}_eps{EPS:g}_nr{NR}_cfl{CFL:g}"
    np.savez(f"/home/claude/cmp01/fwgrow01_series_{tag}.npz", t=ts, A=As)
    json.dump(out, open(f"/home/claude/cmp01/fwgrow01_post_{tag}.json", "w"), indent=1); print(json.dumps(out), flush=True)
