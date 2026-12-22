# ALADIN Driver

The ALADIN Native-Cylindrical MHD Driver: its earlier generations (v1.0, v2.5, v3.1 AIL), the v4.0 development and Driver campaigns (DRV-01, DRV-03, DRV-04R, KINK-01), and the Gen I release **v4.0.2** with its code, report and CPU/GPU evidence.

## Archive and references

- **v4.0.2 (Gen I release):** [10.5281/zenodo.24654690](https://doi.org/10.5281/zenodo.24654690). `v4.0.2/SHA256SUMS.txt` is kept as published: two files it names are not in this repository, and `MANIFEST_v4.0.2.sha256` checks the contents of the code archive after unpacking it (see [Known limitations](../LIMITATIONS.md)).
- The Driver campaigns and their results are summarised in the main [README](../README.md#quantitative-results).

## Files and fingerprints

Verify every file at once from inside this folder with `sha256sum -c FOLDER_SHA256SUMS.txt` (Linux) or `shasum -a 256 -c FOLDER_SHA256SUMS.txt` (macOS); each line must report `OK`. Fingerprints in the table are shown in groups of four characters for readability.

| File | Bytes | SHA-256 |
|---|---:|---|
| `ALADIN_Driver_v40.tar.gz` | 11,995,820 | `4bec 9ea7 90ae ddfb beb6 eaae c693 3aaf c989 e6a5 c7e2 56da 59ef 1350 57eb 157e` |
| `ALADIN_Driver_v401_Report.pdf` | 586,794 | `e170 2a7c cfab 75e0 aa67 c20c c905 e12a 48c2 742e 4b80 1e85 c9c4 d9cf 3091 6e9d` |
| `ALADIN_Driver_v40_DRV01_Report.pdf` | 448,709 | `ac8d 55e3 e63d fec9 0220 4179 561f 4a6c 50cf a28f 5641 f574 ba16 71eb d76e e4ab` |
| `ALADIN_driver_v40_DRV01.zip` | 1,452,594 | `52a1 7314 59cc 8935 15f7 5591 33e6 1dc3 8970 a8ae 19d1 08e7 23d3 2bf1 02d4 a5cb` |
| `ALADIN_driver_v40_DRV01_kw01.zip` | 1,466,679 | `857f 13bc 6881 3db0 8d61 5527 59ee 5fc8 bd20 58b5 a123 02d8 ab9a 4f86 a32b f46b` |
| `ALADIN_driver_v40_DRV01_kw02.zip` | 1,502,852 | `c733 b3a3 d0a0 631f d79f 1a84 445a 1e1a 2fd6 1030 ea40 4988 1ebd f742 c6a5 73fe` |
| `ALADIN_driver_v40_DRV01_kw03.zip` | 1,504,530 | `7237 331e e768 8c93 5088 7f7b 7b03 b7ff 55dc e2f1 0d01 2ad0 dc34 1140 1a87 1f2f` |
| `ALADIN_driver_v40_DRV01_run2.zip` | 1,557,051 | `e5c9 dbae c69d e960 4141 f9fb dc6c 1c22 7c59 d15a e2ce 603c e45f 1a06 ec48 2de9` |
| `ALADIN_driver_v40_K01.tar.gz` | 5,719,918 | `5040 3cba 23ae 4836 8a59 7d3c 5e36 7507 e81c d81b b867 a7d0 544d 97dd ca37 3a2f` |
| `ALADIN_driver_v40_kw00.zip` | 774,947 | `c1d5 e69a be20 55c7 5535 50ad 30b4 62b5 442f 2ad5 e361 0fa4 edaa 939b d4e4 b887` |
| `AladinDriver_v1.0/aladin_driver.py` | 45,431 | `6b52 f4d6 e337 d17b 40c8 5ecb 6990 8cd4 4d97 66ef 0e08 708c 23a7 a366 5d42 5d03` |
| `AladinDriver_v1.0/test_driver.py` | 40,260 | `038e ab27 1988 37fc e6e4 066d 20bf 46f5 6af4 7841 7094 6fc4 960d 8253 375b c561` |
| `AladinDriver_v2.5/AladinDriver_v2.5.py` | 57,728 | `2de4 d8d5 ad24 5dbf cdc1 cb29 ee12 41ee 40d7 8394 b0d3 1010 f0dc 22a7 0c41 0e7e` |
| `AladinDriver_v2.5/test_coupled_3kernels.py` | 5,336 | `c7d9 8222 554f 1ff1 6c9b 983c 5120 69da 108d 04de a474 a142 d443 3ca5 8f15 d13c` |
| `AladinDriver_v2.5/test_driver.py` | 40,785 | `cbb2 20e5 553d fc8f 7e43 eba1 5381 4fee b99c c47c 01ea 9ee2 3cbf b32a 50dc 2b7f` |
| `AladinDriver_v2.5/test_e2e_chain.py` | 4,508 | `a0bb 963c 6247 4beb 61b4 3b33 c62b 7364 1874 9753 29cb 6298 17ca b66e eeda 4200` |
| `AladinDriver_v2.5/test_induction_loop.py` | 3,901 | `cf31 d6e2 7036 774c 9770 fba9 1862 9e96 f4da e894 00c8 3577 c054 3ccc 8529 86f5` |
| `AladinDriver_v2.5/test_induction_nonuniform.py` | 3,284 | `5147 1e74 c1f9 a9a9 5083 1396 6413 74b2 c15c 3db0 ba90 5f73 3167 369c bf6b 238a` |
| `Aladin_Driver_v3.1_AIL.py` | 71,409 | `9ca9 f2d9 3163 b6af 16ed 667f c5c4 df40 323d c643 9333 811b 2679 a2e2 8209 d557` |
| `DRV03_code.tar.gz` | 183,013 | `1ede 3e94 6bda 7f0a 3657 1956 2aff 6e64 48d5 f730 c825 c1ef 65b9 498c 6ccb 377f` |
| `DRV04R_code.tar.gz` | 202,910 | `3301 7e45 0d9a b4fb 6704 6809 6ab8 0213 d45f 1345 2987 3799 6627 239f 1f05 3291` |
| `drv03_A_part1_D03.npz` | 5,306,737 | `5272 8944 48e6 0da8 8814 7ddc 474a 3a38 72a7 1442 d225 8f8a af30 c773 6f8e b9e1` |
| `drv03_A_part2_D06.npz` | 6,850,535 | `84d0 7aec 7c9f 8680 e3a0 b84c 6724 f725 b146 75f5 fd6c fc5f 23a0 6ff6 e8bb 8372` |
| `drv03_states_cpu_B.npz` | 2,550,493 | `fee7 17bd b7b2 9859 db4b faf3 710c cfec d397 4616 cea4 0ee3 a957 d222 b74f f79d` |
| `drv03_states_cpu_C.npz` | 2,562,286 | `7f7d 7d52 b713 bbec 6d06 58fc b9fa ebc2 342c 7cb6 0abd 6226 1de0 0d6a 0e5c 628e` |
| `drv04r_states_cpu_A.npz` | 5,295,286 | `37fe 5243 0b81 e5d9 a3f1 f2c3 dc38 7fc9 9b32 0ac4 d753 6eb7 7b85 efb7 1bc5 a1d2` |
| `drv04r_states_cpu_B.npz` | 2,547,521 | `a1b5 4af0 1d80 5a89 7de5 4a65 2318 df5b ae3c ccd0 a0d2 4d42 1b29 c2ce 4759 4fe8` |
| `drv04r_states_cpu_C.npz` | 2,550,407 | `586f 4821 e8a7 8803 1606 2dbc 4b94 ae74 9d45 0fcc 57cd 5396 ecb8 6af9 8cb3 cd8a` |
| `v4.0.2/ALADIN_AXIS02_LIM01_diagnostics.tar.gz` | 1,532,586 | `4c2a b16f 80bc 6cd0 c698 a758 f075 dc62 e1ca 40da adf8 576c b0b4 af32 ade1 f9ad` |
| `v4.0.2/ALADIN_Driver_v4.0.2_Report.pdf` | 187,060 | `a11f 81bf 803d 3680 6d72 d022 9e75 7105 c598 7615 df59 279a 03a5 63b6 45ea 0390` |
| `v4.0.2/ALADIN_Driver_v4.0.2_code.tar.gz` | 10,959,193 | `4e43 53a7 d5cb 2025 6326 6f5e 815d 4072 791f fdbf a872 ecab 4b47 cd45 9757 6803` |
| `v4.0.2/ALADIN_v4.0.2_cpu_evidence.tar.gz` | 1,664,288 | `6df6 06e7 cd67 39df 7db8 e99d df59 7729 8307 664e dede 7884 333d 0701 732b 345d` |
| `v4.0.2/ALADIN_v4.0.2_gpu_evidence.tar` | 706,560 | `fb55 a68b 3399 4bed 1608 8c95 e04d 20c7 a82f 9ff9 21f4 b8f2 680c 134a 1fd9 4b7b` |
| `v4.0.2/MANIFEST_v4.0.2.sha256` | 26,482 | `5899 2058 b08c cee0 01b1 8f9b a19d 46d9 56d4 6e8f 14f7 d3c9 e0e1 cff7 098a 91c8` |
| `v4.0.2/SHA256SUMS.txt` | 787 | `6045 8564 cf27 2ded 41b7 1435 8972 b2b9 5b8e 481d 208d d4d5 140e 768d 616b 2f83` |
| `v4.0.2/ZENODO_text.txt` | 4,617 | `b85e 99fd 4f2a 2de2 c2dc 17b9 015b b3d7 d060 a0c4 512d fce2 e92f 9e8a 4fdc 3a3e` |

---
[Back to the main README](../README.md) · [Release Register](../RELEASES.md) · [Reproducing](../REPRODUCING.md)
