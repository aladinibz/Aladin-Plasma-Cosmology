# ByByte — Pillar III

**Reproduce the numbers, bit for bit.**

- The Driver must give **bit-identical results** on CPU and GPU in FP64, with a tolerance of exactly zero, within each campaign's documented scope. It does, on NVIDIA L4, T4 and A100.
- When it did not, the cause was hunted down and fixed, and every story is published: a `x ** 2` that CUDA and NumPy round differently; initial states that LAPACK builds differently on two machines; a start-up divergence projection that uses NumPy's FFT on the host even in a GPU run; an end time derived from a LAPACK eigenvalue. The lesson: every number that shapes a run is either computed by the certified kernels or frozen from one machine.
- Identical source code is not enough. In LAYER3-01 the same NumPy version gave different last bits for `exp` and `pow` on CPUs with and without AVX-512, because NumPy chooses its machine code at run time. A preflight caught it before the campaign started. The fix pins the arithmetic environment of the campaign's processes, checks the effective dispatch, and refuses to run otherwise. Hardware support is added as qualified execution profiles, never by overwriting a verified path.
- Bit identity does not prove correctness — two implementations can reproduce the same mistake. That is why MMS and ByByte complement each other.

## Evidence

- GPU = CPU bit-identical within each campaign's stated scope, on NVIDIA L4, T4 and A100 · e.g. DRV-05, all four parts; K01 run 3 (run 2 **FAIL** on bitwise equality, kept)
- **LAYER3-01**: the arithmetic-environment amendment that makes two different CPUs reproduce the reference jobs bit for bit · [10.5281/zenodo.24983386](https://doi.org/10.5281/zenodo.24983386)
- Driver v4.0.2 bit-reproducible start-up (EGLM-02) · [10.5281/zenodo.24654690](https://doi.org/10.5281/zenodo.24654690)

---
[ALADIN OpenScience](../README.md) · [Back to the main README](../../README.md) · [Known limitations](../../LIMITATIONS.md)
