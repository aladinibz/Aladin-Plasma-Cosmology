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

## Files and fingerprints

Verify every file at once from inside this folder with `sha256sum -c FOLDER_SHA256SUMS.txt` (Linux) or `shasum -a 256 -c FOLDER_SHA256SUMS.txt` (macOS); each line must report `OK`. Single files can be compared with the table.

| File | Bytes | SHA-256 |
|---|---:|---|
| `Aladin_Limiter/ALADIN-LIM-Classical-08V-OpenScience-Bundle.tar.gz` | 100,933 | `2a36a6070ca688001da34c0983293bf788aa802375ed391b14e9f6fc0b1e17a0` |
| `Aladin_Limiter/ALADIN-LIM-evidence-2026-11-27.tar.gz` | 74,182 | `020cfcd2f169fe9f2efc3f775162106a03ea39a0db2b70af1f796f2997be01bd` |
| `Aladin_Limiter/ALADIN-LIM_Volume-II_G24_Technical_Report.pdf` | 113,748 | `a29f33ba4c9109985e57f23a993124383bd3f619bcede9ad2957231d5884b9c6` |
| `Aladin_Limiter/ALADIN-LIM_Volume_III_G59_Technical_Report.pdf` | 446,213 | `609d11cbe7e5fdeafd0f1a8c1ab3feed1f6e7d6bb17b12b9917d12bf765d3713` |
| `Aladin_Limiter/ALADIN-LIM_v0.3.27_Technical_Report.pdf` | 81,314 | `9e2871afe13fa4adb295ae106d54d3a2161e8743025e6a5d8411945e4593b721` |
| `Aladin_Limiter/VOLUME_III_CLASSICAL_SCALAR_LIMITER_COMPLETE.tar.gz` | 122,137 | `7d901b86449d4eb66653576d1dea2b3d39e406f572dbfd4fb8452ca6895fe4c1` |
| `Aladin_Limiter/cc.py` | 6 | `477144cc9aa7eb3be9e6f44f2a7c3aff09ed66b3beddeffc760e47b4e317b55e` |
| `Curl/ALADIN_UCT_CURL_v1.3.tar` | 5,212,160 | `9c073a43097aa6d013284a9ecd2f678583c0bc8d17d5a7100c4e2b1f263a286d` |
| `Curl/ALADIN_UCT_CURL_v1.3_Verification_Report.pdf` | 253,970 | `eff6082e9a7d67805bd831da942e643d612a756e458f24be7d90f8fb54b2c2d5` |
| `Curl/ALADIN_UCT_CURL_v16_code.tar` | 1,208,320 | `787850b8ff432fb09a051fb3f84dba8f71a00c2e217638def39c175f813cdb17` |
| `Curl/ALADIN_UCT_CURL_v16_code.tar.gz` | 376,202 | `f1300d810091364b60de6b5358da81f4af797f2f8a396054c97f3ce27cc67161` |
| `Curl/ALADIN_UCT_CURL_v16_evidence.tar` | 204,800 | `fe7c2d2e1cb90207577e0accd4a806f924a2a2d7ad064d0857148a766a94081f` |
| `Curl/ALADIN_UCT_CURL_v16_evidence.tar.gz` | 132,565 | `c2b989518e6d1170edea6b831deeb61ea367a5591df4d8f63a9843977033c922` |
| `Curl/ALADIN_uct_curl_v14.tar` | 8,314,880 | `b9224f9dda56fd50b567ae81b49f44dfca3269b2ac8995efb74807ca7da53d3a` |
| `Curl/ALADIN_uct_curl_v14_Verification_Report.pdf` | 248,679 | `22b7360db72904fde085198ca80b10b86f25e62947ba8c09fb3d94c4ba2239ac` |
| `Curl/ALADIN_uct_curl_v15_Verification_Report.pdf` | 216,356 | `b2150b4ff5b6b8699349e48d9e1cd39e60a4a174539420023db2af9fa11157f2` |
| `Curl/SHA256SUMS.txt` | 379 | `2158b1bed4a63422e2844e8d55482a7da251fe65207ceefd479a42d02921754c` |
| `Curl/ZENODO_text-2.txt` | 3,388 | `ba389c33342009c8426a8cc0c13291dcd571ca428abf747166a08668e6418254` |
| `Curl/test_uct_curl.py` | 21,099 | `1a51ee555aee9cd2e296d22cc690d6db19fbffc7060b5bf00ce1cfa176247620` |
| `Curl/uct_curl_karnel.py` | 8,483 | `514e4903bfb15f59790916effe24d435e6d0919e48cf239258dcd309c81df8e8` |
| `EMF/ALADIN_uct_emf_v02.tar.gz` | 573,382 | `e7231936a60bd6bf8811df479cefc8cec82afca311cc4f6d7ce8e0edeaa533d1` |
| `EMF/ALADIN_uct_emf_v021.tar` | 1,832,960 | `4b85074cbf56a4dcfa24bc8be5ee4097e7aa38cb601f0b40e06b84f9b14a3a63` |
| `EMF/ALADIN_uct_emf_v021_Verification_Report.pdf` | 245,640 | `14b7842c702ceafb752f97c9f369cf1709ca0902c0ad6af22d23f8be400d7dc1` |
| `EMF/ALADIN_uct_emf_v02_Verification_Report.pdf` | 312,058 | `4c53ca6920afa12bc00c23d98015dc6032680f4f0c366ffac543e3003ebff2cd` |
| `EMF/aladin_uct_emf_production.py` | 5,226 | `1b6c25dd9017b6f613ad1d4dd8ab52b3730594905b025b988fa45a01f9809638` |
| `EMF/test_uct_emf.py` | 10,633 | `c991b27300ea21269d80e678147cc581be883a7932588f5f3292c79b620954c3` |
| `EMF/uct_emf_karnel.py` | 10,583 | `b793efc325f2fd54ac7f6577f97adef2f1c1d9dad293ae7df09ad0679eb41502` |
| `Entropy/Manifold/ALADIN_gyro_v03.tar.gz` | 685,596 | `9357abf71962bd3e77e4920e5e5d2e1ab89444be5af747253fb639060ef585a0` |
| `Entropy/Manifold/ALADIN_gyro_v03_Verification_Report.pdf` | 197,899 | `319eaabdc444f9c5f6fbe46ee83bf51ae230db8e629582047fd5c6a1c1fcd7d6` |
| `Entropy/Manifold/Gyrotropic/12moment_gyro.py` | 20,769 | `f85c1056e60d23311997cf72264c5958133d7236266b25c04369f046c59aeefd` |
| `Entropy/Manifold/Gyrotropic/diag.py` | 882 | `e5dc534f62d3ffe21f55eb9ec4ab9ce66c16be9697dbb1d5cccd9824c03916ea` |
| `Entropy/Manifold/Gyrotropic/ent_acceptance.py` | 9,871 | `5d167fe9fe8507ba318592be833a3cb8694c28c2d21b1e4bd82b61e82b6bd77a` |
| `Entropy/Manifold/Gyrotropic/gyrotropic_cylindrical_kernel.py` | 20,769 | `f85c1056e60d23311997cf72264c5958133d7236266b25c04369f046c59aeefd` |
| `Entropy/Manifold/Gyrotropic/validate_gyrotropic_v3.py` | 7,524 | `f8d4bac31d0e350df600218696320c03aa4093d8a63b60b14daca2b7bed80f01` |
| `Entropy/entropy.py` | 266 | `b04e4b73b14b8c86c2fcd6077236ad222b3cca4c9d4b37eb1d18ff652f411876` |
| `GLM/ALADIN_eglm_v02.tar.gz` | 509,469 | `d93ec6612e9672712978b9e332409dd7a7af9ddbd6d1712ad763414b82c6eadd` |
| `GLM/ALADIN_eglm_v02_Verification_Report.pdf` | 260,977 | `9be09fb8203071c7d3a893c7df7294f845b2dca02182f77246a22bc28d0fa0a4` |
| `GLM/eglm_production.py` | 9,889 | `c0cc2632debe1b1aa04b75dba1048502aa0e06583d1987e5855b59ee05f47f91` |
| `GLM/eglm_tests.py` | 75,097 | `d63f467ce0f494f03de1587b9fd8003c2ca00af6efe2bf39238e0777e8e0b8bb` |
| `GLM/glm.py` | 9 | `745dcbec514c9094082e34261eb028daf5cf0b22006ec22a6be0d8b81f6344e6` |
| `GLM/glm_cleaning_suite.py` | 7,565 | `5d3276b40cf87bbeedb79f753b6989fc4c16e47b0b6bd7a9405eb6d4c6dc0d03` |
| `GLM/glm_cylindrical_ho_kernel.py` | 9,776 | `fe363bf60b3ef2e840095f96c872d4bc3a288e8f9ff5e3b1efa11f175b9fb742` |
| `GLM/glm_final_preintegration.py` | 8,212 | `faf342ecbd036b1c3fc1d7f3a5a8d81ebf4f04bb1f964353185cd7cbfb062e3b` |
| `GeometryAlgebra/ALADIN_G2_kernel_v01.tar` | 655,360 | `3efc528924e646ef70c68e789d0d8b7532e919f9256d747859b9f31237bc58df` |
| `GeometryAlgebra/ALADIN_G2_v1.0_First_G2-Covariant_MHD_Diagnostic.pdf` | 301,445 | `44b8d672c53b87323516bcd4268c438d0d904a46ce14c96de1f01e562b8eb0c1` |
| `GeometryAlgebra/g2_confirmation_suite.py` | 6,746 | `0caf4b0216026b924e79b5203450b1d7381f13fbcb24f970922520b940e949b5` |
| `GeometryAlgebra/g2_karnel.py` | 16,972 | `a81ec9b97dfcb4999ec7ea61788ccce2abf6a7b4f78920df4c4b3e8186abb0b3` |
| `GeometryAlgebra/run_g2_kernel.py` | 16,972 | `a81ec9b97dfcb4999ec7ea61788ccce2abf6a7b4f78920df4c4b3e8186abb0b3` |
| `HLLD/ALADIN_hlld_v052.tar` | 3,215,360 | `6af6308eb5081da00ab10ff4245c0232deffa2aa50d67daf82f26b2da702e6de` |
| `HLLD/ALADIN_hlld_v052_Verification_Report.pdf` | 354,307 | `ff62e9fa85e4fa18eceaffd5345f0f76679916c3ef3eba9588f9cabfccdc4e1b` |
| `HLLD/HLLD_Zpinch/hlld_x_kernel.py` | 9,447 | `87abfca4aaf72cc833e554e99500bac03d25c6900ac4ffc7c62c44795bcf722e` |
| `HLLD/HLLD_Zpinch/hlld_y_kernel.py` | 8,731 | `27371dc3c44d8b3dc73929a4760b894df2162773b4e1a111f04de7e82b6c7002` |
| `HLLD/HLLD_Zpinch/hlld_z_kernel.py` | 8,715 | `492278e68955376481b28f9313f25fd5bef16a17a369c9151d1a6108d64487a9` |
| `HLLD/HLLD_Zpinch/residual_cylindrical.py` | 3,846 | `bb9e7a5e5a7202de6138705628bf321f75b51b71d9de35d06171c6bdc88294a4` |
| `HLLD/HLLD_Zpinch/test_conservation.py` | 5,198 | `815feabad4fa1620b0d5bbe311e8674adfb417f88f19fd2ec60e284a6f02a83f` |
| `HLLD/hlld.py` | 9 | `745dcbec514c9094082e34261eb028daf5cf0b22006ec22a6be0d8b81f6344e6` |
| `PRIM/ALADIN_prim_v01.tar` | 1,556,480 | `b53a34e30d3f1a72a40748fe7b5104b32f2f533293323a3dd8aa2f1db53ed0f0` |
| `PRIM/ALADIN_prim_v01_Verification_Report.pdf` | 276,860 | `88fd5576a3a70af9be86bdcd63f4afc90e4488443ce097ae0a832bdb7d118280` |
| `PRIM/prin.py` | 361 | `7b1219a6c03f6c2c182ac41d2dd748f247a68bcfd01c9a0e21cf1ffe40e10e5e` |
| `Residual/ALADIN_RESIDUAL_v011_Report.pdf` | 293,689 | `1854c34f9cb9a8e2dbacab870be2fd8cbb94f9bf78f07aec3237012148a80e2a` |
| `Residual/ALADIN_RESIDUAL_v011_code.tar.gz` | 358,078 | `8c1cab9bee766ff12c19c8fcbd5bf17fc5c1d2500a22519853f2ec1f6fdaf6ba` |
| `Residual/ALADIN_residual_v01.tar` | 798,720 | `54415e857a99a7f6a37472f62ec7897e9010aa8115efb988c72dfeee7e9e548a` |
| `Residual/ALADIN_residual_v01_Verification_Report.pdf` | 247,936 | `dac29c8b3d9dbcc62aeb0deba4822b059a8a47f09b1f4f9ee073e7958bf2bcca` |
| `Residual/residual.py` | 12 | `9eb35ad4fcf028a1f4f4227b6494f872694c8fac2cc0b5430f4042264d79bcd0` |
| `UCT_Assembly/test_uct_assembly.py` | 13,998 | `6974a2b0df15098df083cf9f225cd29b59ee5f988308b33d4b845879c6b133e9` |
| `UCT_Assembly/uct_assembly_kernel.py` | 15,127 | `6c81e461c53a5f89994c60d801a255be0c0f745242675be4222744c485401eda` |

---
[Back to the main README](../README.md) · [Release Register](../RELEASES.md) · [Reproducing](../REPRODUCING.md)
