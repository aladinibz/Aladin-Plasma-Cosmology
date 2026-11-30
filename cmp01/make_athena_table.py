"""CMP-01: write the far-wall eigenmode table for Athena++ from farwall_modes.npz, EXACTLY reproducing ALADIN's profile function
(fwmode_run.prof: linear interpolation on the oracle's native nodes, r = 0 node by parity, clipped at R).  Nodes = union of all native
nodes, so the piecewise-linear profile is identical (not re-interpolated).  Columns: r, then Re, Im of rho, vr, vp, vz, p, Br, Bp, Bz."""
import numpy as np, sys, importlib.util, hashlib
m = int(sys.argv[1])
spec = importlib.util.spec_from_file_location("fwrun", "/home/claude/cmp01/fwmode_run.py")
sys.argv = ["fwmode_run.py", str(m), "1", "0", "48", "16", "16", "1"]; F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)
Z = F.Z; nodes = {0.0, F.R}
for key in ("m0_rf", "m0_rc", "m1_rc"):
    if key.startswith(f"m{m}"): nodes |= set(np.asarray(Z[key]).tolist())
r = np.array(sorted(x for x in nodes if 0 <= x <= F.R)); names = ("rho", "vr", "vp", "vz", "p", "Br", "Bp", "Bz")
cols = [r] + [part for n in names for part in (F.prof(n, r).real, F.prof(n, r).imag)]
fn = f"/home/claude/cmp01/farwall_mode_m{m}.tab"
with open(fn, "w") as f:
    f.write(f"# CMP-01 far-wall eigenmode m={m} k=2pi beta_a=1 R=3 from farwall_modes.npz (sha256 64dfac9d73d85c0f...)\n")
    f.write(f"# sigma {F.SIG.real!r} {F.SIG.imag!r}\n# nrows {len(r)}\n")
    for row in zip(*cols): f.write(" ".join(repr(float(x)) for x in row) + "\n")
print(fn, len(r), "rows, sha256", hashlib.sha256(open(fn, "rb").read()).hexdigest())
