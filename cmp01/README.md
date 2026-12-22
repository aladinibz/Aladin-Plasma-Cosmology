# CMP-01 — ALADIN v4.0.2 vs Athena++

The first pre-registered comparison: the frozen protocol v1.0, Part B protocol, the Athena++ development record, the far-wall growth runs (FWGROW-01) with their environment and REC records, and the report.

## Archive and references

- Protocol: [10.5281/zenodo.24678882](https://doi.org/10.5281/zenodo.24678882) · Part B protocol: [10.5281/zenodo.24726095](https://doi.org/10.5281/zenodo.24726095) · Results: [10.5281/zenodo.24741238](https://doi.org/10.5281/zenodo.24741238)
- Athena++ was raced at commit `1395e2f543f4368d448cb1a2cf92ba1f910e3416`.
- Files in this folder are frozen evidence. Some scripts and logs contain the absolute paths of the machine where they ran; they are left unchanged so that their fingerprints still match.

## Files and fingerprints

Verify every file at once from inside this folder with `sha256sum -c FOLDER_SHA256SUMS.txt` (Linux) or `shasum -a 256 -c FOLDER_SHA256SUMS.txt` (macOS); each line must report `OK`. Single files can be compared with the table.

| File | Bytes | SHA-256 |
|---|---:|---|
| `ATHENA_DEV01_SHA256SUMS.txt` | 994 | `efbad7cdd9aebca8570f3c788caa00a20b6bed02b82d6c3703ccb98d0f0dcd44` |
| `ATHENA_DEV01_github_upload.zip` | 677,657 | `6a07d26b72c19099dd81ac5db7e629403cae961516dc71b54a8020c87d3dc51e` |
| `ATHENA_DEV01_record.txt` | 1,598 | `b3c9c004d33855de1f099a25d8f1a6b5da3985e233f4118899663b9c7efe20bf` |
| `CMP01_REPORT_v1.0.pdf` | 2,240,739 | `f4d026aec5f83b2794088c394d20c859dc2bcd69f02f46975fea775a92baa3f7` |
| `CMP01_v1.0.zip` | 2,312,887 | `ed5f5845b863d29e25f59aaa00ee02892fda35c200c71e3a68e19a8bd10f9c69` |
| `FWGROW01_ENV.txt` | 272 | `5f0c893da163c796dcb3faef2d47bc8f1f939678961252d2af09f0f547c192ea` |
| `FWGROW01_ENV_claude_full.txt` | 2,535 | `5d76cae6bc79df3874876129beb0cf41f4a1cff9dd6cf4e53a2df22294b2f7ca` |
| `FWGROW01_ENV_colab_full.txt` | 2,233 | `42c32cd3a76d23e019ba7f43883be2ff068fa337304d56ac1eeb9a4a523ab6b0` |
| `FWGROW01_MANIFEST.sha256` | 1,155 | `0b9e8501cd5a2cd90e72ea43581589d5d601966c5d46e1656e1860eb2bbda23f` |
| `FWGROW01_POSTPLAN.txt` | 1,243 | `d0173552d046c5b9fbd9183f4d19f1210943acb292b3e037eb76b91bf976b8bc` |
| `FWGROW01_POSTPLAN_amend1.txt` | 1,369 | `fe4e30c851bd1349fa2af48a5b02fa5535f1c59e3c31bdc4dbe7ae93cdd00a9a` |
| `FWGROW01_POSTPLAN_amend2.txt` | 1,037 | `2c081bbd31e39f56ca5ecf647e47a29349824bd6e6890c065db8b43a672e104e` |
| `FWGROW01_POSTPLAN_amend3.txt` | 592 | `2a7fdfcde58fa1d7de3833d5d149360c600b260b1caf45899905d9ca4264ee1f` |
| `FWGROW01_REC01_colab_output.txt` | 2,338 | `8607d86c537077810597b3b04cbfe1b8518125e7081aea93e7ed8449bb79943a` |
| `FWGROW01_REC01_record.txt` | 2,314 | `de35cdc8ae916aa24545d4d295a015b705d36c0e101e58dfa6103e3c492c9c74` |
| `FWGROW01_REPRO_colab.tar.gz` | 455,816 | `663329c4e7d21963d4cf7b5ebcdde8e96b4771238d30ff110ee7e12a05436546` |
| `FWGROW01_github_upload.zip` | 468,514 | `e91bba17018d9d96ba1b8c776258d7277ea5c0beb4e29a856fc7f7e70670defd` |
| `PartB_v1.0/CMP01_PartB_protocol_v1.0.md` | 25,595 | `347cdd3a189b04666f27a4c5fe00e8f02030616b25a87a4b1ffc7706d7b6b468` |
| `PartB_v1.0/CMP01_PartB_v1.0.zip` | 5,231,411 | `bc2b797af9a53dca32f7400514fcf72de1b945dd1301d7e59fa4632cb58d53aa` |
| `ZENODO_text_CMP01_v1.0.txt` | 2,362 | `1a303a9920e65be59ee08a802f0ca0cdf429009d41a01931331a5f79640678eb` |
| `athinput.farwall` | 656 | `7b45f8ca085513d63d82f46ebd2f42cce6881f32509590d843f3ff7253775b2c` |
| `farwall.cpp` | 12,303 | `297f19fd6a331e64854a3b452f4817fdde70136bdb870eb7d04f71e027ca0798` |
| `farwall_mode_m0.tab` | 883,423 | `95f080ba8ef468633f73ff0cf1d374131d6fff31811b1865cd518dfb8aca7c17` |
| `farwall_mode_m1.tab` | 441,106 | `bd9ab8a1d92d83450e2b4ee032f14422de6cb5188f7070a5708e6017e8b57943` |
| `fwcontrol.py` | 3,440 | `c1c6de1cc98ba98ca5f76ebb921f383658abc705e0b9e29ef4f583317a9eb17f` |
| `fwgrow01.log` | 5,073 | `1e16f373b9bb73543a48afef3cc473fc821b0c7a0cba0e315ea75cf79e342380` |
| `fwmode_run.py` | 5,845 | `81e8245e4454e22687389801213dad18108229e7a4d91180bfc714595e36f2f5` |
| `fwmode_series.py` | 6,740 | `ff831d1f3bf7d30eb5ed66afd614981a786fa09f734b77a02cfdad99f279a27b` |
| `grow_m0.hst` | 120,927 | `308bb521913c95aa6e4bcd72afa43b219351a8b615d7857b0de11f10c5c299c4` |
| `grow_m0.out` | 443 | `191428512bd8d2402f1a91609a799152fa6d816bb2c3c65350a777c121648ef2` |
| `grow_m1.hst` | 120,801 | `984b7aeff0721361fbb0dba27b86314dac7a08360103e69a37065943fb79bf44` |
| `grow_m1.out` | 443 | `42a82d5b9b97d6c3cc334b22d4caed919e778b419d5dffde3b1f0c8f418d4bf9` |
| `make_athena_table.py` | 1,483 | `e2a560891f008952f9a36fa6e7b65d58e72e49d5e6f1c7a168bd867b9c996a19` |
| `static.hst` | 8,883 | `0c433ca0e30ad39d2e2526cd91d45b95dd983dc02ca363efa897a6aa4ca4a8a1` |

---
[Back to the main README](../README.md) · [Release Register](../RELEASES.md) · [Reproducing](../REPRODUCING.md)
