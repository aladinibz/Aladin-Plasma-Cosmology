"""CMP-01 T1 shared growth-rate analysis (ONE script for both codes).  Input: a native per-step history (t, Re A, Im A) from either code.
Protocol v0.3 section 4 + ChatGPT v0.3 review: no change to the codes' time steps; ln|A| interpolated linearly onto the 261 times
t = 2.00, 2.05, ..., 15.00; no extrapolation; zero / non-finite amplitudes reported (never removed); native-sample fit on [2, 15] reported;
residual rms / max / curvature; early [2, 8.5] vs late [8.5, 15] slopes; saturation indicator max|A|/|A(0)|.  All uncertainties relative to g_ref.
Usage (library): fit_history(t, A, g_ref) -> dict.   CLI: python3 cmp01_fit.py history.npz g_ref  (npz keys t, A)."""
import numpy as np, json, sys

T_GRID = np.round(2.0 + 0.05 * np.arange(261), 10)


def _ls(t, y):
    X = np.vstack([np.ones_like(t), t]).T; c, *_ = np.linalg.lstsq(X, y, rcond=None); r = y - X @ c
    se = float(np.sqrt((r @ r) / max(len(t) - 2, 1) / np.sum((t - t.mean()) ** 2)))
    return float(c[1]), r, se


def fit_history(t, A, g_ref):
    t = np.asarray(t, float); A = np.asarray(A, complex); out = dict(n_native=int(len(t)), g_ref=g_ref)
    bad = ~np.isfinite(A) | (np.abs(A) == 0); out["invalid_samples"] = int(bad.sum())
    out["t_first"], out["t_last"] = float(t.min()), float(t.max())
    if not np.all(np.diff(t) > 0): out["time_not_increasing"] = int(np.sum(np.diff(t) <= 0))
    if bad.any() or t.max() < 15.0 - 1e-12 or t.min() > 2.0:
        out["status"] = "INCOMPLETE" if t.max() < 15.0 - 1e-12 else "INVALID_SAMPLES"; return out
    keep = np.concatenate([[True], np.diff(t) > 0]); t, A = t[keep], A[keep]; y = np.log(np.abs(A))
    yi = np.interp(T_GRID, t, y)                                   # interpolation only: T_GRID inside [t_min, t_max]
    g, r, se = _ls(T_GRID, yi)
    sel = (t >= 2.0 - 1e-12) & (t <= 15.0 + 1e-12); gn, rn, sen = _ls(t[sel], y[sel])
    e = T_GRID <= 8.5 + 1e-12; l = T_GRID >= 8.5 - 1e-12; ge, _, _ = _ls(T_GRID[e], yi[e]); gl, _, _ = _ls(T_GRID[l], yi[l])
    curv = float(np.polyfit(T_GRID - T_GRID.mean(), yi, 2)[0])
    out.update(status="OK", growth=g, growth_hex=g.hex(), rel_err=(g - g_ref) / g_ref, n_grid=len(T_GRID),
               u_fit=se / abs(g_ref), growth_native=gn, u_interp=abs(g - gn) / abs(g_ref),
               resid_rms=float(np.sqrt(np.mean(r ** 2))), resid_max=float(np.abs(r).max()), curvature_ln_per_t2=curv,
               growth_early=ge, growth_late=gl, early_late_rel=abs(ge - gl) / abs(g_ref),
               fit_quality_pass=bool(abs(ge - gl) / abs(g_ref) <= 0.01),
               saturation_maxA_over_A0=float(np.abs(A).max() / np.abs(A[0])))
    return out


def tie(eA, uA, eB, uB):
    """operational tie convention (protocol v0.3/v0.4 section 8; not a statistical confidence interval)"""
    return abs(abs(eA) - abs(eB)) <= 2.0 * np.hypot(uA, uB)


if __name__ == "__main__":
    z = np.load(sys.argv[1]); print(json.dumps(fit_history(z["t"], z["A"], float(sys.argv[2])), indent=1))
