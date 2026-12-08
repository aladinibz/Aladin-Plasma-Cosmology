# FREEZE B — ORACLE certification campaign 01 — manifest (FROZEN)
ALADIN Plasma Cosmology · Founder & PI: Bucurenciu Mihai Alexandru (ALADIN) · AI assistant Team: SuperGrok, Claude, ChatGPT · 8 Dec 2026

**FROZEN. Founder authorization: 2026-12-08T14:55Z (8 Dec 2026, 15:55 CET), in his words: "lets gooo bro :D".** Publication: the Founder.
Pre-freeze checks at authorization: frozen checksum list 38/38 OK (list sha256 ce4c409bc6bc01d8f0aacebab38150f2bf1d57db7838818343c0db01b8339437);
production check 17/17 PASS; Freeze A decision core b486935287f54fbb… unchanged. Prepared version of this manifest preserved as
`FREEZE_B_ORACLE_campaign01_MANIFEST_PREPARED.md` (sha256 5ce0659c…). Prepared archive: 8bf76ed5cf58cc8a5d0566203a4e037f6fe5990b23be255d0d9c0b6a3646ee65.
Independent reviewer (ChatGPT): r6 approved; re-verification of r6 archive 398ea338… with 134/134 tests and "Reviewer approval: GRANTED"
(`FREEZE_B/review_FREEZE_B_R6_reverification_FINAL_APPROVAL_ChatGPT.txt`); final preparation review "Reviewer approval: GRANTED",
17/17 production check reproduced independently under Python 3.13.5 (declared runtime 3.13.18; patch-level difference, both PASS), 38/38
checksums, B-1…B-5 accepted, no blocking findings (`FREEZE_B_FINAL/review_FREEZE_B_FINAL_preparation_ChatGPT.txt`). The earlier R6 review
text referenced by the reviewer was not relayed; it will be added as evidence if supplied. Governing methodology: **Freeze A** (manifest f6b7de9f…), untouched.

## What is frozen
- **Campaign specification** `campaign01.json` (sha256 21f2f6d0…; 535 bytes, canonical JSON): campaign "ORACLE-campaign-01", coverage
  matrix = spec §4 (18 cells, verified identical to the reviewed `FULL_MATRIX`), **minimum 18 scored challenges**, naive-arithmetic trap required.
- **B-2 closed:** `FROZEN_CAMPAIGN_SHA256` in `oracle_score.py` is bound to that digest. The change from the approved r6
  (`oracle_score_r6.py`, preserved) is exactly 2 lines: the bound constant, plus the self-test now setting the UNSET state explicitly
  (the module is no longer unset). No decision logic, tolerance, coverage or obligation changed.
- **Instruments:** `oracle_score.py` (b5f62769…, 62/62), `oracle_schema.py` (835030c3…), `oracle_commit.py` (8a53f060…, 40/40),
  `oracle_tar.py` (ff980b70…, 18/18), `oracle_ubound.py` (2f460b43…, 14/14), `M2_source_replay/`, and the Freeze A decision core
  `oracle_decide.py` v4 (b4869352…, unchanged).
- **Production configuration check** `freeze_b_production_check.py`, run from a different working directory, with the real campaign file
  and NO test injection: **17/17 PASS** (`freeze_b_production_check_output.txt`). Runtime: Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1 (trusted, declared).
- **Decisions:** B-1 canonical tar = `oracle_tar.py` v3 (supersedes the "oracle_commit.py v2" wording in spec §2); B-2 above; B-3 no
  statistical gates; B-4 free-text notes allowed, preserved, unscored, never a substitute for structured findings; B-5 no per-challenge
  deadline, every attempt preserved, no answer-key access before final submission.
- **Governing documents:** the spec draft (§§1–8) as amended by supplement S2 and findings records r3–r6, and the compatibility policy
  P1–P8 (schema). Where a later record amends the spec, the later record governs. The spec §6 test counts (24/24, 12/12, …) are historical;
  this manifest's counts govern.

## Trust scope (stated, unchanged from review)
Trusted runtime; in-process modification out of scope; digest equality, not proof against every collision; unreadable-file cases simulated
(root container); `certifiable` is never True from the scorer alone (O6 and each authorized exclusion are external obligations, decided by the Founder).

## Preserved, NOT frozen (evidence)
Every earlier instrument version (`*_v1`, `*_r2…r6`), historical manifests (designated in `MANIFESTS.md`), all reviews S1, R1–R5 and the
R6 re-verification, all findings records, self-test outputs, sensitivity runs, and every failed attempt in ATTEMPTS.log.

## Status after Freeze B (now in force)
ORACLE scientific certification **WITHHELD** until campaign 01 is executed and scored. Next: ChatGPT designs the blind challenges from
Freeze A + Freeze B only; the Founder holds the key and publishes the commitment before the operator sees any package.

SHA-256 of every frozen file: `FREEZE_B_ORACLE_campaign01.sha256` (38 entries; sha256 ce4c409bc6bc01d8f0aacebab38150f2bf1d57db7838818343c0db01b8339437). This manifest is not listed in it.
