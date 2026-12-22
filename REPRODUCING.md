# Reproducing ALADIN Results

> **Never ask the scientific community to believe a result that you could instead give them the means to verify.**

Every ALADIN result is published with the means to check it. This guide explains how to verify an archived release and how to rerun its experiments.

## 1. Verify the files you downloaded

Every release ships a SHA-256 list (`SHA256SUMS.txt`, `MANIFEST_*.sha256` or a `*_SHA256SUMS` file). Check every file against it before using it:

```bash
# Linux
sha256sum -c SHA256SUMS.txt
# macOS
shasum -a 256 -c SHA256SUMS.txt
```

Every line must report `OK`. A single mismatch means the file is not the published one: download it again from the Zenodo record.

If a checksum list names a file that is not in this repository, take that file from the Zenodo record of the same release and check it there. Known cases are listed in [LIMITATIONS.md](LIMITATIONS.md).

**macOS note:** Safari unpacks `.gz` files on download by default, which changes their bytes. Before downloading archives, turn off *Safari → Settings → General → Open "safe" files after downloading*.

## 2. Find the release you need

The [Release Register](RELEASES.md) lists every archived release in publication order, with its DOI and scope. Each Zenodo record contains:

- the frozen source code, fingerprinted by SHA-256;
- the campaign design with its pre-registered acceptance criteria;
- the raw results and the generated report;
- the environment record (Python, NumPy, CuPy and CUDA versions, CPU and GPU);
- reproduction instructions for that campaign.

## 3. Rerun an experiment

1. Unpack the release and verify it as in step 1.
2. Recreate the recorded environment. Versions matter: ALADIN's bit-level checks compare results exactly, and different library builds can change the last bits of floating-point results (see the LAYER3-01 reproducibility note in the README).
3. Run the campaign script named in the release's instructions. Each run writes its results together with their SHA-256 fingerprints.
4. Compare your fingerprints with the published ones. **ByByte** campaigns expect identical bytes; other campaigns state their numerical tolerances in their frozen design.

## 4. Comparison campaigns (CMP-01, CMP-02, CMP-03)

The comparison codes are not redistributed. Each campaign records the exact version of the code it was benchmarked against:

| Campaign | Comparison code | Version recorded in the protocol |
|---|---|---|
| CMP-01 | Athena++ | commit `1395e2f543f4368d448cb1a2cf92ba1f910e3416` |
| CMP-02 | PLUTO | 4.4-patch4 |
| CMP-03 | MPI-AMRVAC | v3.2, commit `c45d846` |

Obtain the comparison code at that exact version from its official source, then follow the campaign's protocol record on Zenodo.

## 5. What a successful reproduction means

- Matching fingerprints establish byte identity between the compared artifacts. Independent execution and recorded provenance are additionally required to demonstrate computational reproduction.
- They do not by themselves prove the physics is right. That rests on the verification against exact solutions, manufactured solutions and independent references described in each campaign.
- **Failures are part of the record.** If your reproduction disagrees with a published result, that is a finding: please report it, with your environment record, through a GitHub issue or by email (aladinibz@proton.me). It will be published with the work.

## 6. Independent reproduction

Independent reproduction by others is the strongest check of all, and it is welcome. If you reproduce an ALADIN result, your report can be added to the record with credit.
