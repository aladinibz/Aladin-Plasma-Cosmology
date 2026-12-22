# Aladin ProofTrail — Pillar VIII

**Principle: traceability.** Every conclusion carries a verifiable trail back to its evidence: which run, which code, which frozen criteria, which records, in which order.

## Qualification

ProofTrail was qualified as Pillar VIII on 16 December 2026 in **PTQ-01**, within its frozen scope (the INT-10 evidence dependency graph): official scoring and an independent replay, **166/166 PASS**. Every failure, defect and correction stays in the record, and no qualification is claimed beyond that scope.

- PTQ-01 evidence, v1.0: [10.5281/zenodo.25293947](https://doi.org/10.5281/zenodo.25293947)

## In Driver v5.0 (in development)

ProofTrail becomes part of every sealed run:

1. **PRE-COMMIT** before the first step: code, configuration, frozen criteria and field registry.
2. **A chain of records** during the run, each linked to the one before.
3. **A seal** at the end of the bundle.
4. **An independent verifier**, sharing no code with the run, that walks the whole trail again and withholds the science verdict, with its reason, if any link disagrees.

See [Gen II — Driver v5.0](../../GenII_Driver_v5.0/README.md).

## Applied to the lab itself (22 December 2026)

The inventoried ALADIN research history since 16 November 2026 was put under its own trail: **79,594 ledger entries**, each with its SHA-256 fingerprint, original date, origin and place in the archive, sealed by a single master fingerprint. Each future ledger version opens with the fingerprint of the one before it. Earlier work is anchored independently by this repository's commit history (from 9 November 2026) and by the Zenodo DOIs.

- Status: the arranged archive copy and its independent audit are in progress. The public ledger and its Zenodo record will be added here after the audit. Lab logs and AI review rounds stay private and are not part of the public ledger.

## Scope

ProofTrail proves where a conclusion came from and that its evidence is unchanged. It does not by itself prove that the conclusion is physically correct: that rests on the verification and validation described in each campaign.

---
[ALADIN OpenScience](../README.md) · [Back to the main README](../../README.md) · [Known limitations](../../LIMITATIONS.md)
