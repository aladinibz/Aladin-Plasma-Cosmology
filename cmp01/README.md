# CMP-01 — ALADIN v4.0.2 vs Athena++

The first pre-registered comparison: the frozen protocol v1.0, Part B protocol, the Athena++ development record, the far-wall growth runs (FWGROW-01) with their environment and REC records, and the report.

## Archive and references

- Protocol: [10.5281/zenodo.24678882](https://doi.org/10.5281/zenodo.24678882) · Part B protocol: [10.5281/zenodo.24726095](https://doi.org/10.5281/zenodo.24726095) · Results: [10.5281/zenodo.24741238](https://doi.org/10.5281/zenodo.24741238)
- Athena++ was raced at commit `1395e2f543f4368d448cb1a2cf92ba1f910e3416`.
- Files in this folder are frozen evidence. Some scripts and logs contain the absolute paths of the machine where they ran; they are left unchanged so that their fingerprints still match.

## Files and fingerprints

Verify every file at once from inside this folder with `sha512sum -c FOLDER_SHA512SUMS.txt` (Linux) or `shasum -a 512 -c FOLDER_SHA512SUMS.txt` (macOS); each line must report `OK`. Fingerprints in the table are shown in groups of four characters for readability.

| File | Bytes | SHA-512 |
|---|---:|---|
| `ATHENA_DEV01_SHA256SUMS.txt` | 994 | `edfa 2ac5 400a 38e2 9fc4 3561 ad0a d3df 9707 f288 5acd d89c d997 d974 d28a 682a 2957 0b67 fb0c 85d2 4f53 9cbe 36fe a18f d15f 100c d3b5 9cb7 3ef2 3520 95e8 b4a2` |
| `ATHENA_DEV01_github_upload.zip` | 677,657 | `4b27 e660 4ccf 0d51 e32f b34f fac2 5e54 1526 43cb ab45 c44b 15b2 1a00 43df 0070 fa1e daec 7efa cb99 e049 2784 9363 5f6a f4c4 d72e 1c81 be17 006b 02e7 094b d76a` |
| `ATHENA_DEV01_record.txt` | 1,598 | `8970 acd0 069b bac9 797d 71df a9ab df8c c894 b236 d11e 36b3 6674 9d75 3848 ee17 eb1d e4fc 1568 c941 6d8b d7ee f28b e473 e207 9c7f 6a9a 8878 01fb a9ac 8199 4a8f` |
| `CMP01_REPORT_v1.0.pdf` | 2,240,739 | `776c 58a1 6b9d a634 269d 5d89 766c 0a96 f855 1a25 91a9 17cf 13c9 5628 8412 1544 b17c 4ecf 99e6 9acb e5e1 9a90 bf2b 3f44 ec0b 7b25 2cab 923d 253a 9f10 529a 8a4e` |
| `CMP01_v1.0.zip` | 2,312,887 | `a6b9 fb92 1cab 8734 3a1b 74c3 303c 897c ec2c e1ee 557b 7420 8fc9 7667 1459 bb93 7159 1d53 e96e 02a6 6f98 2726 7810 44d0 f8e9 6254 ac8d 903e 8d81 a184 0dab 3602` |
| `FWGROW01_ENV.txt` | 272 | `730b 314c 5d2d 1777 57e4 a807 600c c620 b732 51a1 6f00 31fe 3f5a e919 d3f4 743b a09e 0de9 9c54 eaf2 f0fc f731 a893 6e62 f3fb e3be 33ae b026 1e73 e8b2 23f0 51fe` |
| `FWGROW01_ENV_claude_full.txt` | 2,535 | `1cd3 357a 94ab ce20 b7d3 d876 4b82 768d 4bc1 86e3 cb5c 0837 1bf7 721a e300 4c32 7257 75f9 9bc4 77e3 1f0f 4ba7 fab2 6b62 76f2 0725 3a79 0dea b4d5 4319 2395 c2f8` |
| `FWGROW01_ENV_colab_full.txt` | 2,233 | `0f1c a23b afc4 58b9 1cf7 f8e0 0333 fcac 18f0 b5eb 0611 4964 7cf2 ec0b 849a 1272 2c6e 9c80 7515 fc32 8489 1ef2 eb67 f66e 590a 097e a08e 5161 a03b ca07 1ae9 287a` |
| `FWGROW01_MANIFEST.sha256` | 1,155 | `b023 3ea1 473b a1af d526 090e d441 a835 fbad 16d2 e3bb 5151 d3e4 48f0 f5e0 f908 6a5a c7f4 0b9c 9192 71e0 28bc 0495 2abd 1b68 fd79 34ae b75d 548b c751 fbe6 61be` |
| `FWGROW01_POSTPLAN.txt` | 1,243 | `db0f eda4 e263 6fd8 6fe1 aa76 567b 0957 85b2 bd5a 19d6 9360 c172 93d6 2d62 1294 e2b5 eba9 2170 2b42 8c15 0906 5c72 83f0 8daf a5c0 c36c f73a 076f 5257 106e ad11` |
| `FWGROW01_POSTPLAN_amend1.txt` | 1,369 | `8688 20b2 1f84 bc60 de93 dee0 0f89 ca5c 00db d10e da70 db73 e9ab 8950 58fb c961 0659 63ed 31eb 33c3 a697 f0e4 40f6 2159 a72d c151 039a 4496 aa51 17c1 632c 2ea3` |
| `FWGROW01_POSTPLAN_amend2.txt` | 1,037 | `c1a6 2aa2 d3cf df5b 34c8 bb23 d9c0 6afb 7a9a e92e 97c4 66c3 e33e b1ee b16b 372d 8ec8 51a4 6bc9 6022 3f6d 4150 9bbe fd4f 4c40 4801 3845 f6f6 ed10 9ec7 7c11 da31` |
| `FWGROW01_POSTPLAN_amend3.txt` | 592 | `3d6d 15af 6d46 976c 1897 8c82 7480 2c3f d806 f9b1 49d7 14a8 fb4b 3049 1e01 0e1c 0ddf a510 0c00 ba41 3f5d 9795 16df d53c aafe 0e0f 0a77 9e5d b845 e2e7 b2c5 ba08` |
| `FWGROW01_REC01_colab_output.txt` | 2,338 | `5fdc 39eb f0fc ec05 7f56 84d1 1bda bc6d 6e42 053c 25c0 62b9 b9ff aed4 5d7d ee26 ae33 1b59 af47 3625 f6d1 fdb0 7dfd 9168 7582 d4e0 e26f 566e ca9a 3f36 f891 c1f6` |
| `FWGROW01_REC01_record.txt` | 2,314 | `c859 c2f0 1988 c774 2fb7 e97d 3b23 a37d 38fb 95e0 a032 4b07 451e 960f b6f0 21c7 9bbb 4f52 05a1 db91 9b5c 98dc fe0c 1585 639d 702f 1708 7827 dfe2 2c65 97f4 e88e` |
| `FWGROW01_REPRO_colab.tar.gz` | 455,816 | `5fdb d570 6d90 f41e 72e1 342b 28da bfa9 0297 0d8d ec25 e833 c544 f4b1 9707 cccb 9f0d e995 0a47 215f e1c8 ae69 a7fd 91e7 adf1 debf e6ad a2f3 73ee 359c c195 ff0e` |
| `FWGROW01_github_upload.zip` | 468,514 | `f418 47a1 977b fee1 a49a 3fc0 a3a0 8b79 8ba4 4499 1ece 5c15 21b2 42b7 191a 8f0b 76a2 f852 6cd7 0962 6a7a 5eee 0376 535f 7567 dc07 c5ce eefa db41 abf4 8f05 e1c8` |
| `PartB_v1.0/CMP01_PartB_protocol_v1.0.md` | 25,595 | `bf5a c3c3 d1bf 6a72 38c3 84d0 ac01 4abd 69cf 2380 64a8 1f67 da4f 22f2 6bd2 18d3 8007 53ec 09a2 896d 8044 f8ae 6c64 8bb0 d84f cd65 135a 0e69 75f8 5949 0800 a54e` |
| `PartB_v1.0/CMP01_PartB_v1.0.zip` | 5,231,411 | `e39f 8e2f a0e9 9364 1fd7 2fca 3b5a 2c9c 96bc 90b7 765d 0e3e 34f5 fadf 0d7a 686f cc66 733d ead6 5d87 331b 3025 2364 5970 9b70 7143 419e a324 7099 7a69 3486 68b3` |
| `ZENODO_text_CMP01_v1.0.txt` | 2,362 | `abce 0f5a 0685 e896 a005 b88b ef42 042b f6bb 64db 991c 48b0 e75a 3028 0df4 aebf 38ce bc05 b6fc 4129 e0b1 4e2e 4a7b 0d45 24ad 6f01 e40d b3c3 1abe ba27 f0d4 5adb` |
| `athinput.farwall` | 656 | `db8f b130 54f5 03c9 e9bb bf9d 9e11 9729 b767 06c9 15bd 7a03 5a92 1dbf 0258 77b6 d4a9 2782 4ef1 eee6 4f64 2190 bffc 90ec 8481 f67c 1e1b 714c ccb0 f9c5 d0b1 fb9f` |
| `farwall.cpp` | 12,303 | `19fa 548f ac34 cfcc 51f8 cb4e 8e4c 0e10 0572 2154 de2c 3cec 0a49 04b8 5daa c4e4 7ad8 4625 d2f5 8d71 7a65 00eb 5415 09f8 db70 c286 bc0a f8ca d4e3 24d9 1cb1 e03b` |
| `farwall_mode_m0.tab` | 883,423 | `7582 8a84 3a08 d8aa 4179 af7d ae9e eab8 f39c 7dcf 29aa 82f1 df56 fb00 3792 eacb b53a 0c82 ae91 c35d ef02 5d49 2200 0b96 fe3e 76f0 bbd4 f966 3269 1ba6 3ff0 3aca` |
| `farwall_mode_m1.tab` | 441,106 | `4e9f 25a8 8c05 1bce 7c37 4b63 56f3 e887 27be 01b1 4e03 2ccb bfcf 4be9 29d8 482a 32d3 a6e6 7159 a93a af85 d22d 3c0b b716 f4c4 d328 208a b56d 1693 148d f549 cd54` |
| `fwcontrol.py` | 3,440 | `cd67 b837 09e3 7147 1de7 ba42 4825 d64b b170 8e33 354d 11d5 f674 6c59 9a49 f75c d0de 3157 d3c4 a679 af4b 47eb d061 28c6 78f0 b124 5cf5 911c ed38 1355 52f0 fabf` |
| `fwgrow01.log` | 5,073 | `85ba 80c0 e8ae 0b49 32d4 5c65 8247 966f cfb6 b667 032d f667 4708 a813 bae5 2c90 472f 8e57 f394 b20f 53d6 001f 3ddd 7e3e ecaa 9f60 05b4 756b 771d e4c1 9a71 8c59` |
| `fwmode_run.py` | 5,845 | `0bfe 6041 5d1d 63d7 e29e 7e85 c350 d873 b5f4 c481 41dd 80b7 b65a 3728 4dd6 af27 0a64 fd2e d11a 163d d572 cb26 36b7 2a66 0762 cf07 88fb 51fc 0075 b1ce 66f9 4de4` |
| `fwmode_series.py` | 6,740 | `c185 6257 4ad8 7f27 d6ca 55e1 bad0 88da 007f 49b9 5108 b6d9 b0e2 849d 4aa1 f399 0fcb 990c ce17 deb8 d389 0916 798d a35f dae3 1dba 3d8f 8fd8 407f b905 8cd5 ad6d` |
| `grow_m0.hst` | 120,927 | `fed1 606b 8772 c785 9e0e 35f2 5d02 70c8 b387 d8d4 0af0 57b1 752c 8fa7 5c0a fbbe a652 b450 50d8 36d7 9bde 110e bdcf 6383 dbc4 86c7 ebe4 d427 b8a5 7925 34d1 56f3` |
| `grow_m0.out` | 443 | `6b24 85a2 8c6c 72ba b0ca 4093 db2d 437d c966 a79e 2e1e 3eb5 35f2 fde1 103e 5e8e 431d 8bc8 7d30 d797 3610 c020 699e 6ccc d820 7232 050e 975d c670 c514 4c97 8a0c` |
| `grow_m1.hst` | 120,801 | `3875 39b1 a51c 0c97 19f2 d8d9 94d8 d9e8 5057 2225 5622 0655 a737 3f86 e759 5bb1 a027 5c8f e569 586c 5eca cd61 4813 7162 96c1 a659 e1b5 0310 0e9d a2cf d679 0c1b` |
| `grow_m1.out` | 443 | `2cba eeb6 6ff1 9257 a3c2 e70a ffcc 76b8 50b5 c931 135d 77c7 b5a4 9d89 4bc0 b077 ed45 94e5 8b90 30e2 950d 0b3e 9c58 3e1b e2d9 6fed 3498 eb73 d7e7 dbf8 3a4f fd88` |
| `make_athena_table.py` | 1,483 | `9046 aa61 b12d ade8 5e02 eeda 8980 c429 009f 3842 e594 e2d2 7cf4 0f94 724c 2dfa 078d 9a3f a707 af69 d92d b0e7 3240 4c9a 48a8 b0e3 1d50 5efb ffd9 51be 0541 9274` |
| `static.hst` | 8,883 | `3de8 48b8 01ba fa94 897d 6bcd 4fe2 c8a1 0ca7 15b5 f30a f10b 96d7 8d6b acce 6bcc 6a38 e1f8 942e 7029 3a5c b6c4 90b9 07a2 1b2c 938a 1b02 2717 1db4 a6a0 7b53 428c` |

---
[Back to the main README](../README.md) · [Release Register](../RELEASES.md) · [Reproducing](../REPRODUCING.md)
