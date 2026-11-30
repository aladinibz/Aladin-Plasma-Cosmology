//========================================================================================
// CMP-01: far-wall Z-pinch, eigenmode-initialised linear growth (Athena++ problem generator, Cartesian 3D)
// ALADIN Plasma Cosmology -- Mihai Alexandru Bucurenciu.  AI assistant Team: SuperGrok, Claude, ChatGPT
// mu0 = 1 (Athena++ code units), a = 1, J0 = 1, rho = 1, gamma from <hydro>, beta_a = 1.
//   core r < 1 : B_phi = r/2 - r^3/2 + r^5/6,  p = p0 - [r^2/4 - 3r^4/8 + 5r^6/18 - 5r^8/48 + r^10/60]
//   exterior   : B_phi = 1/(6r),               p = p_ext = beta_a/72,   p0 = p_ext + 47/720
// Equilibrium B from A_z0(r) = -int B_phi dr (point values on edges, face B = discrete curl: div B = 0 to round-off).
// Perturbation (same file and same profile function as ALADIN, see make_athena_table.py):
//   rho, p, v = eps Re[f(r) exp(i(m phi + k z))] at cell centres;  B1 = curl A1, A1 = xi x B0, xi = v / sigma:
//   A1_r = -B_phi xi_z, A1_z = B_phi xi_r, A1_phi = 0  (on edges, as A_z0).
// Boundaries in x, y: "user" = held at the analytic equilibrium (ghost cells and ghost faces), z periodic.
// History: modal projection of v_r onto the reference profile, A = sum v_r conj(f) e^{-i(m phi+kz)} dV / sum |f|^2 dV
//   (the same weights as ALADIN's diag(): volume-weighted, ring average then radial projection; identical in the continuum).
//========================================================================================
#include <algorithm>
#include <cmath>
#include <complex>
#include <fstream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

#include "../athena.hpp"
#include "../athena_arrays.hpp"
#include "../coordinates/coordinates.hpp"
#include "../eos/eos.hpp"
#include "../field/field.hpp"
#include "../hydro/hydro.hpp"
#include "../mesh/mesh.hpp"
#include "../parameter_input.hpp"

namespace {
using cplx = std::complex<Real>;
Real beta_a = 1.0, p_ext, p_axis, R_tab = 3.0, eps = 1e-5, kz = 2.0 * PI; int m_mode = 1; cplx sig;
std::vector<Real> tr; std::vector<cplx> tf[8];          // rho, vr, vp, vz, p, Br, Bp, Bz
enum { FRHO = 0, FVR, FVP, FVZ, FP, FBR, FBP, FBZ };

Real Bphi(Real r) { if (r < 1.0) return r / 2 - r * r * r / 2 + std::pow(r, 5) / 6; return 1.0 / (6.0 * r); }
Real Az0(Real r) {       // -int_0^r B_phi
  if (r < 1.0) return -(r * r / 4 - std::pow(r, 4) / 8 + std::pow(r, 6) / 36);
  return -(11.0 / 72.0 + std::log(r) / 6.0);
}
Real Pres(Real r) {
  if (r >= 1.0) return p_ext;
  Real r2 = r * r;
  return p_axis - (r2 / 4 - 3 * r2 * r2 / 8 + 5 * std::pow(r2, 3) / 18 - 5 * std::pow(r2, 4) / 48 + std::pow(r2, 5) / 60);
}
cplx Prof(int n, Real r) {    // linear interpolation on the table nodes, clipped to [0, R] (as numpy.interp in ALADIN)
  if (r <= tr.front()) return tf[n].front();
  if (r >= tr.back()) return tf[n].back();
  std::size_t hi = std::upper_bound(tr.begin(), tr.end(), r) - tr.begin(), lo = hi - 1;
  Real w = (r - tr[lo]) / (tr[hi] - tr[lo]);
  return tf[n][lo] * (1 - w) + tf[n][hi] * w;
}
// perturbation vector potential (Cartesian components) at a point
void A1(Real x, Real y, Real z, Real &ax, Real &ay, Real &az) {
  Real r = std::sqrt(x * x + y * y); ax = ay = az = 0.0; if (r <= 0.0) return;
  Real phi = std::atan2(y, x); cplx e = std::exp(cplx(0, m_mode * phi + kz * z)); Real b = Bphi(r);
  Real Ar = eps * std::real(-b * Prof(FVZ, r) / sig * e), Az = eps * std::real(b * Prof(FVR, r) / sig * e);
  ax = Ar * x / r; ay = Ar * y / r; az = Az;
}
void EquilFace(Coordinates *pco, FaceField &b, int k, int j, int i, int which) {   // analytic equilibrium face value
  if (which == 1) b.x1f(k, j, i) = (Az0(std::hypot(pco->x1f(i), pco->x2f(j + 1))) - Az0(std::hypot(pco->x1f(i), pco->x2f(j)))) / pco->dx2f(j);
  if (which == 2) b.x2f(k, j, i) = -(Az0(std::hypot(pco->x1f(i + 1), pco->x2f(j))) - Az0(std::hypot(pco->x1f(i), pco->x2f(j)))) / pco->dx1f(i);
  if (which == 3) b.x3f(k, j, i) = 0.0;
}
void EquilCell(Coordinates *pco, AthenaArray<Real> &prim, int k, int j, int i) {
  prim(IDN, k, j, i) = 1.0; prim(IVX, k, j, i) = prim(IVY, k, j, i) = prim(IVZ, k, j, i) = 0.0;
  prim(IPR, k, j, i) = Pres(std::hypot(pco->x1v(i), pco->x2v(j)));
}
// held-at-equilibrium boundaries: every ghost cell and every ghost face of the face
#define HOLD_LOOP(KL, KU, JL, JU, IL, IU, BODY) for (int k = KL; k <= KU; ++k) for (int j = JL; j <= JU; ++j) for (int i = IL; i <= IU; ++i) { BODY; }
void HoldIX1(MeshBlock *pmb, Coordinates *pco, AthenaArray<Real> &prim, FaceField &b, Real time, Real dt, int il, int iu, int jl, int ju, int kl, int ku, int ngh) {
  HOLD_LOOP(kl, ku, jl, ju, il - ngh, il - 1, EquilCell(pco, prim, k, j, i));
  HOLD_LOOP(kl, ku, jl, ju, il - ngh, il - 1, EquilFace(pco, b, k, j, i, 1));
  HOLD_LOOP(kl, ku, jl, ju + 1, il - ngh, il - 1, EquilFace(pco, b, k, j, i, 2));
  HOLD_LOOP(kl, ku + 1, jl, ju, il - ngh, il - 1, EquilFace(pco, b, k, j, i, 3));
}
void HoldOX1(MeshBlock *pmb, Coordinates *pco, AthenaArray<Real> &prim, FaceField &b, Real time, Real dt, int il, int iu, int jl, int ju, int kl, int ku, int ngh) {
  HOLD_LOOP(kl, ku, jl, ju, iu + 1, iu + ngh, EquilCell(pco, prim, k, j, i));
  HOLD_LOOP(kl, ku, jl, ju, iu + 2, iu + ngh + 1, EquilFace(pco, b, k, j, i, 1));
  HOLD_LOOP(kl, ku, jl, ju + 1, iu + 1, iu + ngh, EquilFace(pco, b, k, j, i, 2));
  HOLD_LOOP(kl, ku + 1, jl, ju, iu + 1, iu + ngh, EquilFace(pco, b, k, j, i, 3));
}
void HoldIX2(MeshBlock *pmb, Coordinates *pco, AthenaArray<Real> &prim, FaceField &b, Real time, Real dt, int il, int iu, int jl, int ju, int kl, int ku, int ngh) {
  HOLD_LOOP(kl, ku, jl - ngh, jl - 1, il, iu, EquilCell(pco, prim, k, j, i));
  HOLD_LOOP(kl, ku, jl - ngh, jl - 1, il, iu + 1, EquilFace(pco, b, k, j, i, 1));
  HOLD_LOOP(kl, ku, jl - ngh, jl - 1, il, iu, EquilFace(pco, b, k, j, i, 2));
  HOLD_LOOP(kl, ku + 1, jl - ngh, jl - 1, il, iu, EquilFace(pco, b, k, j, i, 3));
}
void HoldOX2(MeshBlock *pmb, Coordinates *pco, AthenaArray<Real> &prim, FaceField &b, Real time, Real dt, int il, int iu, int jl, int ju, int kl, int ku, int ngh) {
  HOLD_LOOP(kl, ku, ju + 1, ju + ngh, il, iu, EquilCell(pco, prim, k, j, i));
  HOLD_LOOP(kl, ku, ju + 1, ju + ngh, il, iu + 1, EquilFace(pco, b, k, j, i, 1));
  HOLD_LOOP(kl, ku, ju + 2, ju + ngh + 1, il, iu, EquilFace(pco, b, k, j, i, 2));
  HOLD_LOOP(kl, ku + 1, ju + 1, ju + ngh, il, iu, EquilFace(pco, b, k, j, i, 3));
}
// history: projection of v_r on the reference profile (block sums; Athena++ sums over blocks)
Real ProjSum(MeshBlock *pmb, int part) {
  Coordinates *pc = pmb->pcoord; Hydro *ph = pmb->phydro; Real s = 0.0;
  for (int k = pmb->ks; k <= pmb->ke; ++k) for (int j = pmb->js; j <= pmb->je; ++j) for (int i = pmb->is; i <= pmb->ie; ++i) {
    Real x = pc->x1v(i), y = pc->x2v(j), z = pc->x3v(k), r = std::hypot(x, y), dv = pc->GetCellVolume(k, j, i);
    cplx f = Prof(FVR, r);
    if (part == 2) { s += std::norm(f) * dv; continue; }
    Real vr = (x * ph->w(IVX, k, j, i) + y * ph->w(IVY, k, j, i)) / r;
    cplx t = vr * std::conj(f) * std::exp(cplx(0, -(m_mode * std::atan2(y, x) + kz * z))) * dv;
    s += (part == 0) ? t.real() : t.imag();
  }
  return s;
}
Real HstRe(MeshBlock *pmb, int iout) { return ProjSum(pmb, 0); }
Real HstIm(MeshBlock *pmb, int iout) { return ProjSum(pmb, 1); }
Real HstNorm(MeshBlock *pmb, int iout) { return ProjSum(pmb, 2); }
Real HstAbsDivB(MeshBlock *pmb, int iout) {
  Coordinates *pc = pmb->pcoord; FaceField &b = pmb->pfield->b; Real s = 0.0;
  for (int k = pmb->ks; k <= pmb->ke; ++k) for (int j = pmb->js; j <= pmb->je; ++j) for (int i = pmb->is; i <= pmb->ie; ++i) {
    Real d = (b.x1f(k, j, i + 1) - b.x1f(k, j, i)) / pc->dx1f(i) + (b.x2f(k, j + 1, i) - b.x2f(k, j, i)) / pc->dx2f(j)
           + (b.x3f(k + 1, j, i) - b.x3f(k, j, i)) / pc->dx3f(k);
    s = std::max(s, std::abs(d));
  }
  return s;
}
}  // namespace

void Mesh::InitUserMeshData(ParameterInput *pin) {
  beta_a = pin->GetOrAddReal("problem", "beta_a", 1.0); p_ext = beta_a / 72.0; p_axis = p_ext + 47.0 / 720.0;
  eps = pin->GetReal("problem", "eps"); m_mode = pin->GetInteger("problem", "m"); kz = pin->GetOrAddReal("problem", "k", 2.0 * PI);
  std::string fn = pin->GetString("problem", "mode_table");
  std::ifstream in(fn.c_str()); if (!in) throw std::runtime_error("farwall: cannot open mode table " + fn);
  std::string line; Real sr = 0, si = 0;
  while (std::getline(in, line)) {
    if (line.empty()) continue;
    if (line[0] == '#') { std::istringstream h(line); std::string a, b; h >> a >> b; if (b == "sigma") h >> sr >> si; continue; }
    std::istringstream row(line); Real r; row >> r; tr.push_back(r);
    for (int n = 0; n < 8; ++n) { Real re, im; row >> re >> im; tf[n].push_back(cplx(re, im)); }
  }
  sig = cplx(sr, si); R_tab = tr.back();
  if (tr.size() < 10 || sr <= 0) throw std::runtime_error("farwall: bad mode table");
  EnrollUserBoundaryFunction(BoundaryFace::inner_x1, HoldIX1); EnrollUserBoundaryFunction(BoundaryFace::outer_x1, HoldOX1);
  EnrollUserBoundaryFunction(BoundaryFace::inner_x2, HoldIX2); EnrollUserBoundaryFunction(BoundaryFace::outer_x2, HoldOX2);
  AllocateUserHistoryOutput(4);
  EnrollUserHistoryOutput(0, HstRe, "proj_re"); EnrollUserHistoryOutput(1, HstIm, "proj_im");
  EnrollUserHistoryOutput(2, HstNorm, "proj_norm"); EnrollUserHistoryOutput(3, HstAbsDivB, "max_divB", UserHistoryOperation::max);
}

void MeshBlock::ProblemGenerator(ParameterInput *pin) {
  Real gm1 = peos->GetGamma() - 1.0;
  int nx1 = ie - is + 2, nx2 = je - js + 2, nx3 = ke - ks + 2;
  AthenaArray<Real> ax, ay, az; ax.NewAthenaArray(nx3, nx2, nx1); ay.NewAthenaArray(nx3, nx2, nx1); az.NewAthenaArray(nx3, nx2, nx1);
  // edge values: ax at (x1v, x2f, x3f), ay at (x1f, x2v, x3f), az at (x1f, x2f, x3v) -- local index (k-ks, j-js, i-is)
  for (int k = ks; k <= ke + 1; ++k) for (int j = js; j <= je + 1; ++j) for (int i = is; i <= ie + 1; ++i) {
    Real a, b_, c;
    A1(pcoord->x1v(std::min(i, ie)), pcoord->x2f(j), pcoord->x3f(k), a, b_, c); ax(k - ks, j - js, i - is) = (i <= ie) ? a : 0.0;
    A1(pcoord->x1f(i), pcoord->x2v(std::min(j, je)), pcoord->x3f(k), a, b_, c); ay(k - ks, j - js, i - is) = (j <= je) ? b_ : 0.0;
    A1(pcoord->x1f(i), pcoord->x2f(j), pcoord->x3v(std::min(k, ke)), a, b_, c);
    az(k - ks, j - js, i - is) = (k <= ke) ? c + Az0(std::hypot(pcoord->x1f(i), pcoord->x2f(j))) : 0.0;
  }
  for (int k = ks; k <= ke; ++k) for (int j = js; j <= je; ++j) for (int i = is; i <= ie + 1; ++i)
    pfield->b.x1f(k, j, i) = (az(k - ks, j + 1 - js, i - is) - az(k - ks, j - js, i - is)) / pcoord->dx2f(j)
                           - (ay(k + 1 - ks, j - js, i - is) - ay(k - ks, j - js, i - is)) / pcoord->dx3f(k);
  for (int k = ks; k <= ke; ++k) for (int j = js; j <= je + 1; ++j) for (int i = is; i <= ie; ++i)
    pfield->b.x2f(k, j, i) = (ax(k + 1 - ks, j - js, i - is) - ax(k - ks, j - js, i - is)) / pcoord->dx3f(k)
                           - (az(k - ks, j - js, i + 1 - is) - az(k - ks, j - js, i - is)) / pcoord->dx1f(i);
  for (int k = ks; k <= ke + 1; ++k) for (int j = js; j <= je; ++j) for (int i = is; i <= ie; ++i)
    pfield->b.x3f(k, j, i) = (ay(k - ks, j - js, i + 1 - is) - ay(k - ks, j - js, i - is)) / pcoord->dx1f(i)
                           - (ax(k - ks, j + 1 - js, i - is) - ax(k - ks, j - js, i - is)) / pcoord->dx2f(j);
  for (int k = ks; k <= ke; ++k) for (int j = js; j <= je; ++j) for (int i = is; i <= ie; ++i) {
    Real x = pcoord->x1v(i), y = pcoord->x2v(j), z = pcoord->x3v(k), r = std::hypot(x, y), phi = std::atan2(y, x);
    cplx e = std::exp(cplx(0, m_mode * phi + kz * z));
    Real rho = 1.0 + eps * std::real(Prof(FRHO, r) * e), p = Pres(r) + eps * std::real(Prof(FP, r) * e);
    Real vr = eps * std::real(Prof(FVR, r) * e), vp = eps * std::real(Prof(FVP, r) * e), vz = eps * std::real(Prof(FVZ, r) * e);
    Real c = x / r, s = y / r, vx = vr * c - vp * s, vy = vr * s + vp * c;
    Real bx = 0.5 * (pfield->b.x1f(k, j, i) + pfield->b.x1f(k, j, i + 1)), by = 0.5 * (pfield->b.x2f(k, j, i) + pfield->b.x2f(k, j + 1, i)),
         bz = 0.5 * (pfield->b.x3f(k, j, i) + pfield->b.x3f(k + 1, j, i));
    phydro->u(IDN, k, j, i) = rho; phydro->u(IM1, k, j, i) = rho * vx; phydro->u(IM2, k, j, i) = rho * vy; phydro->u(IM3, k, j, i) = rho * vz;
    phydro->u(IEN, k, j, i) = p / gm1 + 0.5 * rho * (vx * vx + vy * vy + vz * vz) + 0.5 * (bx * bx + by * by + bz * bz);
  }
}
