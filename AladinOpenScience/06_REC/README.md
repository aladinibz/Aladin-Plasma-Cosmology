# REC — Pillar VI

**Protect the interrupted experiment.**

Recovery is a tested claim, not an assumption. Long GPU runs checkpoint every 20 minutes and back up to Google Drive; a preflight refuses to start if any file needed at the end is missing; saved work cannot be overwritten by accident; results are packed and downloaded automatically. **REC-01** (26 November 2026, [10.5281/zenodo.24563970](https://doi.org/10.5281/zenodo.24563970)) proves the continuity: a resumed run follows the uninterrupted one step for step, to the last bit, for ideal, resistive and Hall MHD, after three hard kills, on CPU and GPU (**15/15 PASS**); damaged, truncated or foreign checkpoints are refused. Its first run **failed** — a crash *during* a save destroyed the only checkpoint — and the checkpoint manager now writes one atomic file per checkpoint with its hash inside and keeps the previous one. Real Colab disconnects and a browser closed by accident have since been recovered this way, bit-identically.

*Bundle protects the evidence of the experiment. REC protects the continuity of the experiment itself.*

## Evidence

- **REC-01**: a resumed run follows the uninterrupted one step for step, to the last bit, for ideal, resistive and Hall MHD, after three hard kills, on CPU and GPU, **15/15 PASS** · [AXIS-01, 10.5281/zenodo.24563970](https://doi.org/10.5281/zenodo.24563970)
- CMP-02: 8 runs resumed from verified checkpoints across 2 interruptions, **0 runs lost** · [10.5281/zenodo.24837689](https://doi.org/10.5281/zenodo.24837689)

---
[ALADIN OpenScience](../README.md) · [Back to the main README](../../README.md) · [Known limitations](../../LIMITATIONS.md)
