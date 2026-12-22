# ALADIN Driver

The ALADIN Native-Cylindrical MHD Driver: its earlier generations (v1.0, v2.5, v3.1 AIL), the v4.0 development and Driver campaigns (DRV-01, DRV-03, DRV-04R, KINK-01), and the Gen I release **v4.0.2** with its code, report and CPU/GPU evidence.

## Archive and references

- **v4.0.2 (Gen I release):** [10.5281/zenodo.24654690](https://doi.org/10.5281/zenodo.24654690). Verify with `v4.0.2/SHA256SUMS.txt`.
- The Driver campaigns and their results are summarised in the main [README](../README.md#quantitative-results).

## Files and fingerprints

Verify every file at once from inside this folder with `sha256sum -c FOLDER_SHA256SUMS.txt` (Linux) or `shasum -a 256 -c FOLDER_SHA256SUMS.txt` (macOS); each line must report `OK`. Single files can be compared with the table.

| File | Bytes | SHA-256 |
|---|---:|---|
| `ALADIN_Driver_v40.tar.gz` | 11,995,820 | `4bec9ea790aeddfbbeb6eaaec6933aafc989e6a5c7e256da59ef135057eb157e` |
| `ALADIN_Driver_v401_Report.pdf` | 586,794 | `e1702a7ccfab75e0aa67c20cc905e12a48c2742e4b801e85c9c4d9cf30916e9d` |
| `ALADIN_Driver_v40_DRV01_Report.pdf` | 448,709 | `ac8d55e3e63dfec902204179561f4a6c50cfa28f5641f574ba1671ebd76ee4ab` |
| `ALADIN_driver_v40_DRV01.zip` | 1,452,594 | `52a1731459cc893515f7559133e61dc38970a8ae19d108e723d32bf102d4a5cb` |
| `ALADIN_driver_v40_DRV01_kw01.zip` | 1,466,679 | `857f13bc68813db08d61552759ee5fc8bd2058b5a12302d8ab9a4f86a32bf46b` |
| `ALADIN_driver_v40_DRV01_kw02.zip` | 1,502,852 | `c733b3a3d0a0631fd79f1a84445a1e1a2fd61030ea4049881ebdf742c6a573fe` |
| `ALADIN_driver_v40_DRV01_kw03.zip` | 1,504,530 | `7237331ee7688c9350887f7b7b03b7ff55dce2f10d012ad0dc3411401a871f2f` |
| `ALADIN_driver_v40_DRV01_run2.zip` | 1,557,051 | `e5c9dbaec69de9604141f9fbdc6c1c227c59d15ae2ce603ce45f1a06ec482de9` |
| `ALADIN_driver_v40_K01.tar.gz` | 5,719,918 | `50403cba23ae48368a597d3c5e367507e81cd81bb867a7d0544d97ddca373a2f` |
| `ALADIN_driver_v40_kw00.zip` | 774,947 | `c1d5e69abe2055c7553550ad30b462b5442f2ad5e3610fa4edaa939bd4e4b887` |
| `AladinDriver_v1.0/aladin_driver.py` | 45,431 | `6b52f4d6e337d17b40c85ecb69908cd44d9766ef0e08708c23a7a3665d425d03` |
| `AladinDriver_v1.0/test_driver.py` | 40,260 | `038eab27198837fce6e4066d20bf46f56af4784170946fc4960d8253375bc561` |
| `AladinDriver_v2.5/AladinDriver_v2.5.py` | 57,728 | `2de4d8d5ad245dbfcdc1cb29ee1241ee40d78394b0d31010f0dc22a70c410e7e` |
| `AladinDriver_v2.5/test_coupled_3kernels.py` | 5,336 | `c7d98222554f1ff16c9b983c512069da108d04dea474a142d4433ca58f15d13c` |
| `AladinDriver_v2.5/test_driver.py` | 40,785 | `cbb220e5553dfc8f7e43eba153814feeb99cc47c01ea9ee23cbfb32a50dc2b7f` |
| `AladinDriver_v2.5/test_e2e_chain.py` | 4,508 | `a0bb963c62474beb61b43b33c62b73641874975329cb629817cab66eeeda4200` |
| `AladinDriver_v2.5/test_induction_loop.py` | 3,901 | `cf31d6e27036774c9770fba918629e96f4dae89400c83577c0543ccc852986f5` |
| `AladinDriver_v2.5/test_induction_nonuniform.py` | 3,284 | `51471e74c1f9a9a950831396641374b2c15c3db0ba905f733167369cbf6b238a` |
| `Aladin_Driver_v3.1_AIL.py` | 71,409 | `9ca9f2d93163b6af16ed667fc5c4df40323dc6439333811b2679a2e28209d557` |
| `DRV03_code.tar.gz` | 183,013 | `1ede3e946bda7f0a365719562aff6e6448d5f730c825c1ef65b9498c6ccb377f` |
| `DRV04R_code.tar.gz` | 202,910 | `33017e450d9ab4fb670468096ab80213d45f1345298737996627239f1f053291` |
| `drv03_A_part1_D03.npz` | 5,306,737 | `5272894448e60da888147ddc474a3a3872a71442d2258f8aaf30c7736f8eb9e1` |
| `drv03_A_part2_D06.npz` | 6,850,535 | `84d07aec7c9f8680e3a0b84c6724f725b14675f5fd6cfc5f23a06ff6e8bb8372` |
| `drv03_states_cpu_B.npz` | 2,550,493 | `fee717bdb7b29859db4bfaf3710ccfecd3974616cea40ee3a957d222b74ff79d` |
| `drv03_states_cpu_C.npz` | 2,562,286 | `7f7d7d52b713bbec6d0658fcb9faebc2342c7cb60abd62261de00d6a0e5c628e` |
| `drv04r_states_cpu_A.npz` | 5,295,286 | `37fe52430b81e5d9a3f1f2c3dc387fc99b320ac4d7536eb77b85efb71bc5a1d2` |
| `drv04r_states_cpu_B.npz` | 2,547,521 | `a1b54af01d805a897de54a652318df5bae3cccd0a0d24d421b29c2ce47594fe8` |
| `drv04r_states_cpu_C.npz` | 2,550,407 | `586f4821e8a7880316062dbc4b94ae749d450fcc57cd5396ecb86af98cb3cd8a` |
| `v4.0.2/ALADIN_AXIS02_LIM01_diagnostics.tar.gz` | 1,532,586 | `4c2ab16f80bc6cd0c698a758f075dc62e1ca40daadf8576cb0b4af32ade1f9ad` |
| `v4.0.2/ALADIN_Driver_v4.0.2_Report.pdf` | 187,060 | `a11f81bf803d36806d72d0229e757105c5987615df59279a03a563b645ea0390` |
| `v4.0.2/ALADIN_Driver_v4.0.2_code.tar.gz` | 10,959,193 | `4e4353a7d5cb202563266f5e815d4072791ffdbfa872ecab4b47cd4597576803` |
| `v4.0.2/ALADIN_v4.0.2_cpu_evidence.tar.gz` | 1,664,288 | `6df606e7cd6739df7db8e99ddf5977298307664edede7884333d0701732b345d` |
| `v4.0.2/ALADIN_v4.0.2_gpu_evidence.tar` | 706,560 | `fb55a68b33994bed16088c95e04d20c7a82f9ff921f4b8f2680c134a1fd94b7b` |
| `v4.0.2/MANIFEST_v4.0.2.sha256` | 26,482 | `58992058b08ccee001b18f9ba19d46d956d46e8f14f7d3c9e0e1cff7098a91c8` |
| `v4.0.2/SHA256SUMS.txt` | 787 | `60458564cf272ded41b714358972b2b95b8e481d208dd4d5140e768d616b2f83` |
| `v4.0.2/ZENODO_text.txt` | 4,617 | `b85e99fd4f2a2de2c2dc17b9015bb3d7d060a0c4512dfce2e92f9e8a4fdc3a3e` |

---
[Back to the main README](../README.md) · [Release Register](../RELEASES.md) · [Reproducing](../REPRODUCING.md)
