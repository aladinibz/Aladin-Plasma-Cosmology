# The eleven kernels

The computational kernels of the Driver, each with its code, tests, verification report and evidence archive, plus the ALADIN-LIM limiter technical reports. Slot numbers refer to the Driver's kernel registry.

| Folder | Kernel | Driver slot |
|---|---|---|
| `PRIM/` | Conserved-to-primitive recovery | 01 |
| `Entropy/` | GYRO: gyrotropic 12-moment maximum-entropy closure | 02 |
| `GeometryAlgebra/` | G2: read-only G₂-covariant diagnostic | 03 |
| `HLLD/` | HLLD Riemann solvers, radial, azimuthal and axial | 04–06 |
| `Residual/` | Well-balanced residual | 07 |
| `EMF/` | UCT-EMF: upwind constrained-transport edge EMF | 08 |
| `Curl/` | UCT-CURL: cylindrical current reconstruction | 09 |
| `GLM/` | E-GLM divergence cleaning | 10 |
| `UCT_Assembly/` | Constrained-transport magnetic update with axis closure (certified inside the UCT-EMF release) | 11 |
| `Aladin_Limiter/` | ALADIN-LIM admissibility limiter: technical reports v0.3.27, Volumes II–III, Classical 08V | — |

## Archive and references

- Each kernel's Zenodo record is listed in the main [README](../README.md#the-eleven-kernels--purpose-and-archival-references) and in the [Release Register](../RELEASES.md).
- Some file names keep the historical spelling `karnel`; they are frozen, fingerprinted artefacts and are not renamed.
- `GLM/glm.py`, `HLLD/hlld.py`, `Residual/residual.py` and `Aladin_Limiter/cc.py` are placeholder files with no code; the kernels themselves are in the archives and production files next to them.
- `Curl/SHA256SUMS.txt` is kept as published; two files it names are not in this repository (see [Known limitations](../LIMITATIONS.md)).

## Files and fingerprints

Verify every file at once from inside this folder with `sha224sum -c FOLDER_SHA224SUMS.txt` (Linux) or `shasum -a 224 -c FOLDER_SHA224SUMS.txt` (macOS); each line must report `OK`. Fingerprints in the table are shown in groups of four characters for readability.

| File | Bytes | SHA-224 |
|---|---:|---|
| `Aladin_Limiter/ALADIN-LIM-Classical-08V-OpenScience-Bundle.tar.gz` | 100,933 | `6bef 5d23 e368 0eea 429f cd5d 87e2 25e1 687b 23c6 f301 e05a 44cb a945` |
| `Aladin_Limiter/ALADIN-LIM-evidence-2026-11-27.tar.gz` | 74,182 | `36a8 cfa1 e969 1a5f 1bb0 4297 824c 7b22 1f5c dacf 9593 afd3 dca8 d7bb` |
| `Aladin_Limiter/ALADIN-LIM_Volume-II_G24_Technical_Report.pdf` | 113,748 | `70e0 8e63 cc58 ce1c b81e a628 2d80 e90e b27c 8553 58fb 4ec9 5805 77a6` |
| `Aladin_Limiter/ALADIN-LIM_Volume_III_G59_Technical_Report.pdf` | 446,213 | `bb17 4856 a19a da9f 1a2a ec78 ef39 e9f4 9288 9c55 9805 d8da fe14 c6e2` |
| `Aladin_Limiter/ALADIN-LIM_v0.3.27_Technical_Report.pdf` | 81,314 | `af0a 364c 2ed4 93e4 c749 2439 d813 3d91 18bd dfae 1651 4513 ae44 6625` |
| `Aladin_Limiter/VOLUME_III_CLASSICAL_SCALAR_LIMITER_COMPLETE.tar.gz` | 122,137 | `169c f5d8 513e 5e8b 0cb9 fc10 34e5 cbe8 4bc9 6218 1e54 87bc 8445 5bea` |
| `Aladin_Limiter/cc.py` | 6 | `a45f e488 113e 5b82 4c3f 950f a823 315c 87e8 59db 796d a218 871d afce` |
| `Curl/ALADIN_UCT_CURL_v1.3.tar` | 5,212,160 | `e229 f24e f9bc 9027 d1dd 6be3 df2c c008 cadd 037c 871f ce3a 726f dae8` |
| `Curl/ALADIN_UCT_CURL_v1.3_Verification_Report.pdf` | 253,970 | `5523 798b 9aca e259 13f3 e1cf befe bc5d 7f0b 6adc 7325 698f 391f 1739` |
| `Curl/ALADIN_UCT_CURL_v16_code.tar` | 1,208,320 | `e506 803b 31e6 7606 4a60 eec9 ea1a 1972 0b48 3979 f5f2 3c63 5341 ee50` |
| `Curl/ALADIN_UCT_CURL_v16_code.tar.gz` | 376,202 | `f598 da09 5308 716c 86e7 a52f 1916 9c83 12a6 dd4c d4ad 3af4 3396 bc83` |
| `Curl/ALADIN_UCT_CURL_v16_evidence.tar` | 204,800 | `ba80 43e3 db3e b26e fa7e 511a f5bc 6f63 aac3 8567 0dbf a1a3 1067 d78f` |
| `Curl/ALADIN_UCT_CURL_v16_evidence.tar.gz` | 132,565 | `4ff1 1ce9 8ab8 669b 8274 c200 a770 e575 30a4 b6cd b4d1 933f 201f 301d` |
| `Curl/ALADIN_uct_curl_v14.tar` | 8,314,880 | `2c5b f99e f84c 223d c856 9518 8ae5 0f07 25e3 8788 4b8e 5953 0812 996c` |
| `Curl/ALADIN_uct_curl_v14_Verification_Report.pdf` | 248,679 | `e899 0db6 3065 a906 8f04 6f06 4b75 3e22 65a9 07b9 77ba 8314 bce8 d79a` |
| `Curl/ALADIN_uct_curl_v15_Verification_Report.pdf` | 216,356 | `efca 9756 9945 3b67 f4ff 75c4 c1fe 72bd a04f 8aeb 589e 7c63 3179 4f27` |
| `Curl/SHA256SUMS.txt` | 379 | `32bf 217b d32d 309f 1dd2 9d02 12d1 d4eb 07fb 43de 8ca2 e29e a009 9351` |
| `Curl/ZENODO_text-2.txt` | 3,388 | `7dab d783 009e f69f 4307 acc1 c5c5 9216 8c4a 628a 1b54 b5c3 4eb8 e549` |
| `Curl/test_uct_curl.py` | 21,099 | `fcb6 fe54 45b5 da61 4ac2 a7d1 e433 d31e 7455 c004 1533 3ea0 ee0f 5bb1` |
| `Curl/uct_curl_karnel.py` | 8,483 | `6418 4ba9 0695 c881 9da2 9a2e 7c74 f49b 662a aef8 1d23 f3bb 9b6c dc33` |
| `EMF/ALADIN_uct_emf_v02.tar.gz` | 573,382 | `9f97 c025 a31c e2ca dc74 320c ac83 7782 56ff 6e23 8cb0 8024 45e6 10fd` |
| `EMF/ALADIN_uct_emf_v021.tar` | 1,832,960 | `7889 524d 2031 7fc8 34b2 ae24 b1a2 3859 7f53 2355 a778 9a75 0f7a af1c` |
| `EMF/ALADIN_uct_emf_v021_Verification_Report.pdf` | 245,640 | `82ad be11 684f 8563 e5ef de0c 8c27 9cb1 3e9d 8d7e 75c9 f1a0 8b52 c146` |
| `EMF/ALADIN_uct_emf_v02_Verification_Report.pdf` | 312,058 | `28ee cd96 56d9 c96a ba0b 3df0 1d51 763d 4d86 3c5a d01d a21c 9e58 4005` |
| `EMF/aladin_uct_emf_production.py` | 5,226 | `69d7 072c e19f 4de1 68f8 d347 af63 9842 3071 6d78 1fd1 4adb a6d5 f57c` |
| `EMF/test_uct_emf.py` | 10,633 | `af8f e024 4890 d3c6 c8c3 a02a 4ef4 364a 9191 fd78 7790 a76a 84d1 8687` |
| `EMF/uct_emf_karnel.py` | 10,583 | `069f d467 9aa9 25b2 837d 19a6 7090 54d4 3c23 e498 bec9 398d d375 86dd` |
| `Entropy/Manifold/ALADIN_gyro_v03.tar.gz` | 685,596 | `b755 51b6 139a 5657 2ee8 be7e 3102 6fb1 a2cc 7908 c2f8 e8bb 14d6 8c8d` |
| `Entropy/Manifold/ALADIN_gyro_v03_Verification_Report.pdf` | 197,899 | `cd0e 49d5 b60f ed0f 733f 141a 4a12 43e7 4692 8cb4 755c d31a a499 993c` |
| `Entropy/Manifold/Gyrotropic/12moment_gyro.py` | 20,769 | `8465 a1f8 ea51 91c1 cbc1 4497 22fa de43 a515 4820 cf9a 78f0 de50 34a5` |
| `Entropy/Manifold/Gyrotropic/diag.py` | 882 | `c7d1 ea57 9eb2 6844 42ff 660b cf74 e1a9 f26f c9ec b382 7fbd d102 7408` |
| `Entropy/Manifold/Gyrotropic/ent_acceptance.py` | 9,871 | `311a 0423 0ca8 ffd7 790a fea3 d6bb f552 72aa 73be 2e2c f413 5965 f80d` |
| `Entropy/Manifold/Gyrotropic/gyrotropic_cylindrical_kernel.py` | 20,769 | `8465 a1f8 ea51 91c1 cbc1 4497 22fa de43 a515 4820 cf9a 78f0 de50 34a5` |
| `Entropy/Manifold/Gyrotropic/validate_gyrotropic_v3.py` | 7,524 | `473b 4570 8e5d b892 df35 c261 64c5 0c3b 5348 6d93 aba8 9726 f89a 2ea0` |
| `Entropy/entropy.py` | 266 | `26de 5f63 bc55 d9a8 e795 9cb7 a861 6020 9e02 9f72 eefc 20b6 53f2 cd08` |
| `GLM/ALADIN_eglm_v02.tar.gz` | 509,469 | `bc1d 2f60 0da9 e004 ad3c 728b 81c2 c0be 9a70 8782 0af3 1745 5708 5a28` |
| `GLM/ALADIN_eglm_v02_Verification_Report.pdf` | 260,977 | `b270 1e10 baa0 7b4c 1688 fd02 1a29 91db 7753 8dc1 eccf 0d68 037c e6aa` |
| `GLM/eglm_production.py` | 9,889 | `0e03 17a5 dae7 5703 9876 00e9 9aa2 f7ab bc07 06be 30d9 4a93 a8ca 47d2` |
| `GLM/eglm_tests.py` | 75,097 | `783d a5a6 e22e e1de e54c 80f1 6e92 8d95 c066 ec5a c57d 5e4f 3ad8 e0a4` |
| `GLM/glm.py` | 9 | `88e7 afad ac71 e14b cf14 711f d90f 3f35 1ffd b14b b321 c90a 4dba 6f0d` |
| `GLM/glm_cleaning_suite.py` | 7,565 | `3c22 c18a cf99 6bcf b3f5 6101 711e 23aa b0d0 98bd dd4d 1c6d 8d78 6da3` |
| `GLM/glm_cylindrical_ho_kernel.py` | 9,776 | `9f08 8537 2f3b e3ea 9c4a 4940 75f8 4dc6 5299 ea60 8361 13db badc d602` |
| `GLM/glm_final_preintegration.py` | 8,212 | `7b31 f2aa 485e 4933 7092 3f29 e7fb 6c49 d323 ad52 ee42 0809 db92 5efe` |
| `GeometryAlgebra/ALADIN_G2_kernel_v01.tar` | 655,360 | `389e 25f6 2e2c 5794 bb89 2b1b ce5b 2ec0 8674 6236 b59d 2f11 d070 8400` |
| `GeometryAlgebra/ALADIN_G2_v1.0_First_G2-Covariant_MHD_Diagnostic.pdf` | 301,445 | `9cd4 d9a7 d229 2877 e3d1 95d5 299b 5fb6 b4b2 cce0 7bfc 6ec8 7450 829f` |
| `GeometryAlgebra/g2_confirmation_suite.py` | 6,746 | `a4c0 1712 006f bf99 14ac 2995 3624 086d c2c9 15a2 579d 82b5 403d 0ab2` |
| `GeometryAlgebra/g2_karnel.py` | 16,972 | `0a13 649f 118e 8e31 7806 deed a45f 5ed9 f35f 1659 fcb9 c479 3c97 5083` |
| `GeometryAlgebra/run_g2_kernel.py` | 16,972 | `0a13 649f 118e 8e31 7806 deed a45f 5ed9 f35f 1659 fcb9 c479 3c97 5083` |
| `HLLD/ALADIN_hlld_v052.tar` | 3,215,360 | `7fda 6e52 a14f 95bf 28fb d87a c1f3 5ae2 2b70 ce3b 13e4 e674 c1ae ddb4` |
| `HLLD/ALADIN_hlld_v052_Verification_Report.pdf` | 354,307 | `d819 2d03 7897 b484 62f1 f9fb 11f0 2b8b 87b0 291b fe73 5581 877e 8a35` |
| `HLLD/HLLD_Zpinch/hlld_x_kernel.py` | 9,610 | `a377 a0f3 1586 040d 5d76 4fb7 45df 4dc5 a935 b0ab eb53 ecdd 786d 062b` |
| `HLLD/HLLD_Zpinch/hlld_y_kernel.py` | 8,894 | `ea18 538d 8401 b10f 33f5 c313 26b2 e1fc 2a9e 35b9 1387 c991 6dcd 44ab` |
| `HLLD/HLLD_Zpinch/hlld_z_kernel.py` | 8,878 | `e981 34f9 8089 2587 b8df ac0e 8cda a04a 459e dc0c 7a5b 4b43 0b89 9088` |
| `HLLD/HLLD_Zpinch/residual_cylindrical.py` | 3,846 | `1d24 643d 5328 1550 d108 63fb 3fff 82ea 0910 fab6 5caf abc8 3973 ec32` |
| `HLLD/HLLD_Zpinch/test_conservation.py` | 5,198 | `b870 ad45 2eeb 7df4 a30b e4b9 5ccd 81fc aec5 05ed 8efd ff11 5017 d7f4` |
| `HLLD/hlld.py` | 9 | `88e7 afad ac71 e14b cf14 711f d90f 3f35 1ffd b14b b321 c90a 4dba 6f0d` |
| `PRIM/ALADIN_prim_v01.tar` | 1,556,480 | `0c09 242a 767b c404 ed7d 6e5c da32 e9af 3f5e 2e21 b891 7260 47e6 e692` |
| `PRIM/ALADIN_prim_v01_Verification_Report.pdf` | 276,860 | `5f62 f190 7556 3117 06f6 3238 a83b 1964 fec8 cf1b 512e 7c00 55c9 f5f3` |
| `PRIM/prin.py` | 361 | `da7b 92a9 ec16 0940 5aef 530d b8ce 1fcd ca72 fd9c 6e98 5fff 8d88 70f4` |
| `Residual/ALADIN_RESIDUAL_v011_Report.pdf` | 293,689 | `e2bc 8606 a69b abd8 c6fb d716 e4d6 9b78 8f47 3195 d234 e92f b41d c71e` |
| `Residual/ALADIN_RESIDUAL_v011_code.tar.gz` | 358,078 | `4474 3b4d c6af 3e7e bca4 223d 210e 1ab7 5071 e071 4e50 70e6 8d94 11b7` |
| `Residual/ALADIN_residual_v01.tar` | 798,720 | `e1ff cbdc 9167 4767 d94e 3fe0 e148 7587 5297 0d13 3a28 70fa 204f cbe4` |
| `Residual/ALADIN_residual_v01_Verification_Report.pdf` | 247,936 | `d009 3860 43f6 8cd9 a5a3 558f 287f e9a5 3eb1 877a 847c e526 2311 cf1a` |
| `Residual/residual.py` | 12 | `758f 2498 c0aa 85a1 6d95 9808 417e 4607 dce3 592a 717c 657f 7e38 5960` |
| `UCT_Assembly/test_uct_assembly.py` | 13,998 | `1911 1e21 5b90 dc34 97ec f22f be7c e6df 595b 5784 f4a7 9ae5 ffed c13a` |
| `UCT_Assembly/uct_assembly_kernel.py` | 15,127 | `cf2c f58e bd9e 27c9 19d2 c0f9 2367 721b fd2e 18ef ae7c 77cd 10e6 949e` |

---
[Back to the main README](../README.md) · [Release Register](../RELEASES.md) · [Reproducing](../REPRODUCING.md)
