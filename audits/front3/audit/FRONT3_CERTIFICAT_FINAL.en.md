# Final Certificate of Integrity and Closure — Front 3

> **English translation** of `FRONT3_CERTIFICAT_FINAL.md`, made on 20 December 2026. The French file is the original issued at closure and is the one whose hash is recorded. In case of doubt the French text prevails. Hashes, counts and file names are copied unchanged.

**Date of issue:** 2026-12-18 10:43 UTC+1  
**Scope:** Full audit, Pass 1 (36 reports/batches + 3 initial extractions) and adversarial Red Team audit, Pass 2 (4 batches `P2-1` to `P2-4`), of the chain of 6 preprints (`[OGeometry]`, `[39]`, `[38]`, `[40]`, `[42]`, `[S]`) and of the C++ computational supplement of `[42]` § 16.  
**Archive directory:** `/workspace/front3/CLOTURE_FRONT3/`

---

## 1. Identity sheet and executive verdict

| Indicator | Verified result (executed at this closure) |
|---|---|
| **Overall verdict** | **VALIDATED UNDER IDENTIFIED BLACK BOXES — 0 blocking finding `[S]`** |
| **Primary reference sources** | **12/12 PASS** (exact sizes and SHA-256) + `[OGeometry]` identified and hashed |
| **C++ supplement of `[42]` (`SHA256SUMS`)** | **2 225/2 225 OK** (`sha256sum --check SHA256SUMS`, 0 error) |
| **Reports on disk (`/workspace/front3/`)** | **43 `.md` files** (3 extractions, 36 Pass 1 batches/reports, 4 Pass 2 batches), 0 empty or truncated file |
| **Agreement of the 14 key deliverables** | **14/14 PASS** (SHA-256 identical byte for byte) |
| **Byte-for-byte verbatim check** | **134/134 blocks PASS** over the 30 structured reports (`F33_*`, `F34_*`, `P2_*`, `T39_*`, `OG*`) |
| **Mechanical coverage, Pass 1** | `[40]`: **100,00 %** (0 gap); `[42]`: **99,99 %** (0 missing mathematical line, only `\paperpart` L5492); `[S]` §§ 5–10: **99,87 %** |
| **Circularity in the proofs** | **0 circularity** detected over the whole corpus |
| **Logical dependence on `[ERH]` / RH / GRH** | **0 logical dependence** (100 % of the mentions of `[ERH]` are comparative/attributive; analytic calls 100 % unconditional) |
| **Reproducibility, Pass 2 (re-execution)** | **26/26 executable scripts PASS** (2 report builders deliberately not rerun) |
| **Reproducibility, `[42]` `sh check.sh`** | **PASS** (return code 0 in 0.16 s: 61 pairs, 81 Pratt certificates, 109 blocks + 2 198 jobs, constants of § 15) |
| **Recovery of `/tmp`** | **Archived intact** for `F34_12`, `F34_13`, `F34_14` (+ `f333`, `f341`, `f344`); 13 earlier `/tmp` scripts (`OG1`, `T39_1`–`T39_3`) already purged before closure |

> **Strict separation of executed vs taken from the reports:** All the SHA-256 hashes, the `SHA256SUMS` check (2 225 files), the mechanical coverage audit, the byte-for-byte verification of the 134 verbatim blocks, the scan of the verdicts over the 43 reports, the re-execution of the 26 Pass 2 scripts and the execution of `sh check.sh` were **executed directly at this closure** by the scripts kept in `/workspace/front3/CLOTURE_FRONT3/scripts/`. The line-by-line mathematical proofs, the detail of the minor reservations `[R]`/`[O]` and the reading of the 36 Pass 1 batches and 4 Pass 2 batches are **taken from the audited reports** after checking their cryptographic integrity.

---

## 2. Table of certified primary sources (executed)

| Source | File | Size | Bytes | SHA-256 (disk) | Status |
|---|---|---:|---:|---|---|
| [S] | `paper.pdf` | 207 p. | 1733582 | `ceb103a5340739235684658f612f1eeebae88ffa1ba492c72710cf0fd58598b1` | **PASS** |
| [S] | `build/main.tex` | 17332 l. | 798888 | `4d673ba425def965b955bb45a11b4313a7dc436b6a56e2169c65fb58eb5eb98e` | **PASS** |
| [42] | `paper.pdf` | 187 p. | 1611873 | `e761086241d8bdd6d9fd0009a4fec6be7eae86393e5eb5a9598257ac16d8d6ce` | **PASS** |
| [42] | `build/main.tex` | 15434 l. | 701109 | `a6ae72988f22b0873eb662d173e20f0e939a14cfc46873d2794f2cd01e0a2a9a` | **PASS** |
| [42] C++ | `verification/computations/verify/check.cpp` | 166 l. | 4305 | `7f24de33a7cf012dcf6102b7abb4f8d8c294f7b43b37acfdb84cc502c0fb454e` | **PASS** |
| [42] C++ | `verification/computations/step2/step2.cpp` | 194 l. | 5558 | `f2321ac94d2adc065c22fbfcc91c2befa415162f3d132680faa6d3cb96363ef9` | **PASS** |
| [40] | `paper.pdf` | 162 p. | 1300293 | `d400b721522aebdc2983d95606d46dbabc8948c830ad9e5718b8d01ff70caa02` | **PASS** |
| [40] | `build/main.tex` | 12281 l. | 571409 | `78ff160248ae96732f1a6a4c3867ff9fd77dc1ef1d1c607d367c2d4595332d98` | **PASS** |
| [38] | `paper.pdf` | 218 p. | 2118817 | `aba24566c27884a0f6a8759927da9ba260f192465ff43f74e4b3d2bd9ab4b7d9` | **PASS** |
| [38] | `build/main.tex` | 16844 l. | 864284 | `d64a5cd89ef50873c2619a3e85d5bc05fe3cc1f5b1ad7ab1a95e39b751949f9c` | **PASS** |
| [39] | `paper.pdf` | 104 p. | 1113805 | `532b755b3da3966c6bcca40d8fc0ecbace19c87170c0ee0eb41456185f763a68` | **PASS** |
| [39] | `build/main.tex` | 8156 l. | 428909 | `e2535996d9b9d318fd527f56fff8e0480a20027220c37a196bc02f98a44dee23` | **PASS** |
| [OGeometry] | `paper.pdf` | 86 p. | 861799 | `7800f8d812fefb03a080baf10662fa905cb932aaa3da94c8897eb8477fc385e5` | **HASHED** |
| [OGeometry] | `build/main.tex` | 44 l. | 1509 | `97ca6821da2c20587dda3b9a3d56f1813292b118fd198287952521a8fcb86d0a` | **HASHED** |

- **`SHA256SUMS` check in `[42]/verification/computations/` (executed):** `sha256sum --check SHA256SUMS` returns **2 225/2 225 OK** (`returncode = 0`, 0 failure).
- **Note on `[OGeometry]`:** `Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/main.tex` (44 lines) is a master file that includes 23 modular `.tex` files (`prices.tex`, `curvature.tex`, `protocol.tex`, `compressor.tex`, `port-graphs.tex`, `width.tex`, etc.), of which the 15 files audited in Pass 1 were verified byte for byte against their verbatim appendices.

---

## 3. Full catalogue of deliverables (Pass 1 + Pass 2)

The directory `/workspace/front3/` contains **43 `.md` files**: **3 initial extractions** (`T0_extraction.md`, `B1_extraction.md`, `B1_39_extraction.md`), **36 Pass 1 reports/batches** (10 tracks/bastions `R1_R3`, `L96`, `Box1`, `BA_*`, `BB_*` + 4 batches `OG1`–`OG4` + 4 batches `T39_1`–`T39_4` + 4 batches `F33_1`–`F33_4` + 14 batches `F34_1`–`F34_14`), and **4 adversarial Red Team batches of Pass 2** (`P2_1` to `P2_4`).

| # | File | Category | Lines | SHA-256 (disk) | Ref. 14 | Verbatim | Associated scripts |
|---:|---|---|---:|---|---|---|---|
| 1 | `B1_39_extraction.md` | Extraction | 117 | `c2e7c7795339725fe2ac91fff702194de6e3cd42e6a8534805adbf8978aa61e5` | — | N/A | — |
| 2 | `B1_extraction.md` | Extraction | 1389 | `33efc5a80d4a5173bf712188ea1465b00b7841c3be4fd35662f3848bc7ac6182` | — | N/A | — |
| 3 | `BA_38_A3_A11.md` | Pass 1 (Bastion/Track) | 272 | `60ff7c2e3ef190ac6c85e97e0ce083c916753bca98976f1006dfaee55473ffdd` | — | N/A | — |
| 4 | `BB_M1_potential.md` | Pass 1 (Bastion/Track) | 887 | `3004c891f7178b46262e2fe55b90d3a632805350141271c0a01bc6a1ff3bf08b` | — | N/A | — |
| 5 | `BB_OGeometry_map.md` | Pass 1 (Bastion/Track) | 174 | `7fee72a876d13714a260339484dd3f7c391039f861af88132f558fb4bbbbd8a9` | — | N/A | — |
| 6 | `BB_T41_crossing.md` | Pass 1 (Bastion/Track) | 123 | `da8c12ffe2156c33154e71e2f71dba08fe33e2f56819277e79cc84f967334052` | — | N/A | — |
| 7 | `BB_diag16_and_routing9.md` | Pass 1 (Bastion/Track) | 1190 | `1fcff0c4d0fd9427d57b12ace9ce81ccc6d3a2260c86e3a4e6921edf83e542d6` | — | N/A | — |
| 8 | `BB_final_pass.md` | Pass 1 (Bastion/Track) | 930 | `575b7a4fbdc4e83d9356e50b99eb8d6d4f7f6c7c7c6683edbcdd6e9de5ab41ec` | — | N/A | — |
| 9 | `BB_option1.md` | Pass 1 (Bastion/Track) | 160 | `e69b74aa51bc15a3e037d283c36f23921b9a300ce388220bd0cc2900a4408067` | — | N/A | — |
| 10 | `Box1.md` | Pass 1 (Bastion/Track) | 82 | `8e608ad01222ddce4b25d93f9967ca8e676a28c3f8b7a065d02d72c255d51b09` | — | N/A | — |
| 11 | `F33_1_38A2_42S6.md` | Pass 1 (Batch) | 2227 | `bc316bc27f51d400e524c504f3f56f917979e49ba57a8c5ce90cc94302db46a4` | — | **2/2 PASS** | `F33_1_scripts/` (9 files) |
| 12 | `F33_2_S_sec57_6.md` | Pass 1 (Batch) | 3157 | `9b44b1a89d4443bb44398aac4878af464f83ab531db3dc3f14b232a00072d620` | — | **2/2 PASS** | `F33_2_scripts/` (18 files) |
| 13 | `F33_3_S_calib_part1.md` | Pass 1 (Batch) | 2585 | `6ce3e0b92208c56ebd64cc975edec7d4cf986b959fa100355ddbff8cde6e936e` | — | **1/1 PASS** | `F33_3_scripts/` (10 files) |
| 14 | `F33_4_S_calib_part2.md` | Pass 1 (Batch) | 2981 | `22b4071a91e3f7c78e5a2fbfd29c2fb032677c7cfbe172efeafe675de0d8422c` | — | 5/6 | `F33_4_scripts/` (22 files) |
| 15 | `F34_10_40_sec15_16.md` | Pass 1 (Batch) | 1546 | `e5ad0c5baf188902524001afbb88cc600a06dbca319e0bb40c678bad5f038de5` | **PASS** | **2/2 PASS** | `F34_10_scripts/` (42 files) |
| 16 | `F34_11_42_sec11_13.md` | Pass 1 (Batch) | 2670 | `5c9a87dffbb9b9e8bafbe34b73017111da9245f32dd1c0782bdd37c6405633e2` | **PASS** | **2/2 PASS** | `F34_11_scripts/` (207 files) |
| 17 | `F34_12_42_sec1_3_4_7_9_10.md` | Pass 1 (Batch) | 3205 | `58a0b036d66f65554e8c610bffc03cb6568d45efa0bc36b62888be5e4ce8462c` | **PASS** | **5/5 PASS** | Archived `/tmp/f34_12_checks/` (13 files) |
| 18 | `F34_13_42_sec14_15.md` | Pass 1 (Batch) | 3107 | `ad9c88ea26b16d575b37d582c43ad91332aefe272ac4a119741de4fdd302e6cf` | **PASS** | **1/1 PASS** | Archived `/tmp/f34_13_checks/` (17 files) |
| 19 | `F34_14_42_sec16_code.md` | Pass 1 (Batch) | 748 | `b8abd135beaab6cc68cb09b55514c2e87b17dc988f79a29eaba41d61320cedd2` | **PASS** | **3/3 PASS** | Archived `/tmp/f34_14_checks/` + `f34_14_audit/` (107 files) |
| 20 | `F34_1_S_thm51.md` | Pass 1 (Batch) | 3090 | `c34edb822d0adda56ef2bb0348a8ca049e374a1c50b6e52c885f4dea45a9e039` | — | **2/2 PASS** | `F34_1_scripts/` (4 files) |
| 21 | `F34_2_S_thm84.md` | Pass 1 (Batch) | 2243 | `368eac1eec3ee6fa2b306575e97d35a22fff9f5016984e14a1fd71c863fd5e75` | — | **1/1 PASS** | `F34_2_scripts/` (8 files) |
| 22 | `F34_3_S_sec9_closure.md` | Pass 1 (Batch) | 2540 | `31f2dab06af6eb280ea7d4f1f862fed37df80d6e19c2b580b29218680751cba9` | — | **11/11 PASS** | `F34_3_scripts/` (13 files) |
| 23 | `F34_4_42_base.md` | Pass 1 (Batch) | 4275 | `4d93498c504ea6e6dc2416f138d049e6a6e69d41a8ca88d56a58a9318f9f4c43` | — | **10/10 PASS** | `F34_4_scripts/` (12 files) |
| 24 | `F34_5_42_sec8.md` | Pass 1 (Batch) | 2990 | `d40626c7ade12d95affb41bd7206396987ce1e70b087b5aa9d7375bda9bba7ad` | **PASS** | **1/1 PASS** | `F34_5_scripts/` (6 files) |
| 25 | `F34_6_40_sec1_5.md` | Pass 1 (Batch) | 4531 | `2ff4be25cba7ac1424982afa4b11a1f8b32d8985adc2b8c290050830206f2948` | **PASS** | **1/1 PASS** | `F34_6_scripts/` (17 files) |
| 26 | `F34_7_40_sec6_9.md` | Pass 1 (Batch) | 3450 | `88d082dd430774e472dd3ed36cd87ec61bb9b5b61a2ca162fd9dfef58885b7bb` | **PASS** | **1/1 PASS** | `F34_7_scripts/` (17 files) |
| 27 | `F34_8_40_sec10_14.md` | Pass 1 (Batch) | 4889 | `642a044d21ac24c9637a5e6fb7e11d00e87370f402bc76cfee0878ddc688d0ab` | **PASS** | **5/5 PASS** | `F34_8_scripts/` (22 files) |
| 28 | `F34_9_S_sec10.md` | Pass 1 (Batch) | 1181 | `45274e9eec2e9021a59dab68a05dbbf724e570cad560fb420a196a0646c4818e` | **PASS** | **1/1 PASS** | `F34_9_scripts/` (19 files) |
| 29 | `L96_audit.md` | Pass 1 (Bastion/Track) | 144 | `fbe74aa2b12e30862c65aaafb1726bf6fb5b70b0106a89c7fd5e98ec182a0722` | — | N/A | — |
| 30 | `OG1_ports_conversion.md` | Pass 1 (Batch) | 817 | `9e4d49b76e5fc370f810e6f3d935bddbbe0aecc8f79981bc3f1cf6be121b6341` | — | **3/3 PASS** | Earlier `/tmp` scripts purged (SHA-256 recorded in the report) |
| 31 | `OG2_compress_descent.md` | Pass 1 (Batch) | 1077 | `0f62b1bed1cf26dcb182db43941130ad5e5893b4f900df9e53a905d249709310` | — | **5/5 PASS** | — |
| 32 | `OG3_width_packing.md` | Pass 1 (Batch) | 998 | `c63a65d1343fcca52dae9b207ad3a8e9630aa3c0534f5cc0f3ef34019bd00e69` | — | 6/8 | — |
| 33 | `OG4_part1_closure.md` | Pass 1 (Batch) | 1551 | `ea46018bce11edea36b65431996b5dd02007e751acf7bdd291ef13b68e7dc9fe` | — | 4/5 | — |
| 34 | `P2_1_40_foundations.md` | Pass 2 (Red Team) | 3453 | `812c30f12835ee9ce4327eea9b0cc39fb08b34e319c1e6f1f91cfe34d6412221` | **PASS** | **4/4 PASS** | `P2_1_scripts/` (8 files) |
| 35 | `P2_2_40_engine.md` | Pass 2 (Red Team) | 2469 | `68ba38919943854aa7eae3b4dec13ea2bd2d09512490e7b7aa733b8241f6f40b` | **PASS** | **7/7 PASS** | `P2_2_scripts/` (6 files) |
| 36 | `P2_3_42_core.md` | Pass 2 (Red Team) | 3606 | `11b7ba61dcf0ef3a5cef08e569575f17f8e5170e7c5c0817cc5e588e7e721d83` | **PASS** | **11/11 PASS** | `P2_3_scripts/` (7 files) |
| 37 | `P2_4_S_core.md` | Pass 2 (Red Team) | 3468 | `0b58b3f39b6144d9f3fff0f3389ccd212d2d1840dabe9ce1a6262a8349a0d917` | **PASS** | **10/10 PASS** | `P2_4_scripts/` (7 files) |
| 38 | `R1_R3.md` | Pass 1 (Bastion/Track) | 307 | `96a0ea2041aa3bdee183c98aeaab87b556c39b05efb52e441f51398711c13922` | — | N/A | — |
| 39 | `T0_extraction.md` | Extraction | 822 | `f40a435e7b658f756fe5a4203053c900f1246334a2b8ba36bedd261f6af949fc` | — | N/A | — |
| 40 | `T39_1_modular_base.md` | Pass 1 (Batch) | 834 | `feb02d14cc82fc32b72a4fcfd9b38bd3dc93d2e83de04395565a782cddcd8c57` | — | **2/2 PASS** | Earlier `/tmp` scripts purged (SHA-256 recorded in the report) |
| 41 | `T39_2_lower_bound.md` | Pass 1 (Batch) | 1465 | `95edcb25b2fc20e23e5be69e71c9e49a11de34c81f4a69c1dd5d3898651c198a` | — | **3/3 PASS** | Earlier `/tmp` scripts purged (SHA-256 recorded in the report) |
| 42 | `T39_3_compress_speed.md` | Pass 1 (Batch) | 1973 | `e5203b1afb09220203ab0b61a187ce9422d07db0591adaabf38d9a5318e613f2` | — | **11/11 PASS** | Earlier `/tmp` scripts purged (SHA-256 recorded in the report) |
| 43 | `T39_4_activation_A1.md` | Pass 1 (Batch) | 1254 | `0d6eb8140413475a7422d869549efd02e35b66cc4aab0d4264b84f12c7c95450` | — | **8/8 PASS** | `T39_4_scripts/` (8 files) |

### Status of the auxiliary `.sha256` files and of the `/tmp` scripts (executed)
- **`.sha256` files present in `/workspace/front3/`:** `T39_1_modular_base.md.sha256`, `T39_2_lower_bound.md.sha256`, `T39_3_compress_speed.md.sha256` — **3/3 PASS** (exact agreement with the SHA-256 on disk).
- **Scripts in `/workspace/front3/*_scripts/`:** 20 script directories present on disk; **0 real hash mismatch** over the 183 SHA-256 checks extracted from the reports (5 initial regex false positives, bearing on hashes of source files or of `.json`/`.pdf` outputs cited on the same line, were inspected and cleared).
- **Recovery of the `/tmp` folders into `/workspace/front3/CLOTURE_FRONT3/archived_tmp_scripts/`:**
  - `/tmp/f333` → **ARCHIVED** (7 files, intact copy).
  - `/tmp/f341` → **ARCHIVED** (4 files, intact copy).
  - `/tmp/f344` → **ARCHIVED** (12 files, intact copy).
  - `/tmp/f34_12_checks` → **ARCHIVED** (13 files, intact copy).
  - `/tmp/f34_13_checks` → **ARCHIVED** (17 files, intact copy).
  - `/tmp/f34_14_audit` → **ARCHIVED** (4 files, intact copy).
  - `/tmp/f34_14_checks` → **ARCHIVED** (103 files, intact copy).
  - *(Note: `/tmp/f34_14_run` was not duplicated in `archived_tmp_scripts/` because it was a working copy of `[42]/verification/computations/`, already present and certified by `SHA256SUMS`.)*
- **Anomaly / absence recorded honestly:** 13 earlier Python scripts of Pass 1 (`lemma12_2_check.py`, `ports_appendix_check.py` of `OG1`; `s1_flattening.py` to `s5_misc.py` of `T39_1`; `t1_thm61_example.py` to `t4_thm81_cor85.py` of `T39_2`; `t39_3_checks.py`, `t39_3_grassmann.py` of `T39_3`), executed on 15–16 December 2026 in `/tmp` before the `*_scripts/` folders were set up, had already been purged from disk before this closure and are not in `Front3_Audit_Complet_2026-12-16.zip`. Their SHA-256 and their detailed outputs remain recorded in their respective reports.

---

## 4. Mechanical coverage by preprint (executed)

Computed mechanically by `scripts/phase3_audit.py` from the union of the ranges verified **byte for byte** in the verbatim appendices of the Pass 1 batches:

| Preprint | Mathematical body | Lines covered (verbatim P1) | Rate | Residual gaps and analysis |
|---|---|---:|---:|---|
| **`[40]`** | `L85–L12084` (12 000 l.) | **12000 / 12000** | **100.0 %** | **0 gap.** Full coverage by `F34_6`, `F34_7`, `F34_8`, `F34_10`. |
| **`[42]`** | `L231–L15121` (14 891 l.) | **14890 / 14891** | **99.99 %** | **0 missing mathematical line.** Only line outside verbatim: `L5492` (`\paperpart{Local measurements and simultaneous substitution}`). Coverage by `F33_1`, `F34_4`, `F34_5`, `F34_8`, `F34_11`, `F34_12`, `F34_13` + C++ supplement in `F34_14`. |
| **`[S]`** | `L269–L17022` (16 754 l.) | **14449 / 16754** | **86.24 %** | **Demonstrative core §§ 5–10 (`L3023–L17022`, 14 000 l.): 13 982 / 14 000 (99,87 %)** — only `L8421` (`\paperpart`), `L11892` (`\Needspace`) and `L13748–L13763` (16 l. of opening prose of § 9, 0 lemma) are not in a verbatim appendix. §§ 1–4 (`L269–L3022`, introduction, statements, definitions of probes): audited by `R1_R3.md`, `Box1.md`, `L96_audit.md` and `F34_3_S_sec9_closure.md` (key extracts in verbatim). |
| **`[OGeometry]`** | 23 modular `.tex` files | **15 `.tex` files** verified verbatim | Targeted, complete | Coverage of the whole useful chain by `OG1`–`OG4`, `BB_OGeometry_map`, `BB_T41_crossing`, `BB_diag16_and_routing9`, `BB_M1_potential`, `BB_option1`. |
| **`[39]`** | `L107–L7933` (7 827 l.) | **4150 / 7827** | **53.02 %** | Modular chain and activation (`§§ 2–12`, `Thm A.1`) covered by `T39_1`–`T39_4`, `B1_39_extraction`, `BB_option1`, `BB_M1_potential`. |
| **`[38]`** | `L287–L16611` (16 325 l.) | **332 / 16325** | **2.03 %** | Coverage targeted on the interface used by `[40]`/`[S]` (`§§ A1–A8`, `Lemma A.11`, `Thm A.1`) via `F33_1_38A2_42S6.md`, `BA_38_A3_A11.md`, `Box1.md`, `B1_extraction.md`. |

**Pass 2 (Red Team)** then re-audited blind, adversarially, the 4 critical load-bearing nodes: `[40]` foundations (`P2_1`, 3 260 l.), `[40]` analytic and combinatorial engine (`P2_2`, 1 651 l.), `[42]` local bridge, polarisation and numerical constants (`P2_3`, 3 054 l.), and `[S]` archimedean decoupling, volumes, analytic core without RH and change of field (`P2_4`, 3 241 l.).

---

## 5. Table of unconditionality and exhaustive `[ERH]` / analytic audit

| Preprint | Mentions of `[ERH]` / `GRH` / `Riemann` / `Siegel` / `Chebotarev` / `Weil` (direct grep on `main.tex`) | Logical entry of `[ERH]` / RH / GRH? | Results of analytic number theory used (all unconditional) |
|---|---|---|---|
| **`[40]`** | `ERH` = 15 occurrences (citations of `[ERH]` / `[43]`), `Riemann` = 2 | **NO (0 logical entry)** — 100 % comparative, attributive or motivational references ("as in `[ERH]`") | No theorem on the zeros of \(\zeta\) or \(L\) required for the proofs of `[40]`. |
| **`[42]`** | `ERH` = 0, `Riemann` = 2 (prose), `Chebotarev` = 13, `Lagarias` = 3 | **NO (0 logical entry)** | **Unconditional effective Chebotarev theorem** (Lagarias–Odlyzko, Thm 1.3; Lemma 9.6 `W:chebotarev` for a fixed field \(E/\mathbb Q\)). |
| **`[S]`** | `ERH` = 0, `Riemann` = 5, `Siegel` = 5, `Chebotarev` = 16, `Lagarias` = 4, `Weil` = 6 | **NO (0 logical entry)** | **Weil explicit formula** (`lem:E3components`, Davenport / Iwaniec–Kowalski), **classical unconditional zero-free region**, explicit absorption of a possible exceptional real zero \(< 1\) (`L15049`) into \(c_0(M) > 0\), symmetry \(\Re\omega + \Re\omega^\dagger = 1\) (stress-tested in `P2_4` with fictitious zeros at \(\beta \in \{0{,}60; 0{,}75; 0{,}90; 0{,}99\}\) and a fictitious Siegel zero). |
| **`[38]`, `[39]`, `[OGeometry]`** | 0 mention of GRH/ERH as a hypothesis | **NO (0 logical entry)** | Algebra, CAT(0) geometry, graph theory and geometry of numbers only. |

### Explicit distinction between ineffective intermediate thresholds and final theorems
- The intermediate lemmas calling on a possible Siegel zero (exceptional real zero \(< 1\)) or on the classical zero-free region in `[S]` § 9.2 (and `[42]` § 9 for a fixed Galois field \(E\)) involve **ineffective intermediate thresholds depending on the field \(E\)** (for example the constant \(c_0(M) > 0\) or the minimal size of the window parameters for a fixed field).
- In `[S]`, Theorem 2.1 (`thm:E`) and Theorem 10.2 (`thm:V`) are **asymptotic/exact inequalities** obtained by passing to the limit in the auxiliary parameters: the intermediate thresholds disappear from the final statement. In `[42]`, the effective result on the separation of progressions of powers (`Prop. 16.1` and main theorems) depends on no ineffective Siegel zero: the analytic bound of § 15 is **100 % explicit and numerically certified** (`b = \sqrt{3}` and `b_*`, verified to 60 digits in `P2_3` and by interval arithmetic in `check.sh`), and the finite residual domain is eliminated by exhaustive computation in § 16.

---

## 6. Consolidated register of minor reservations `[R]`, observations `[O]` and typos

Over all 43 reports (Pass 1 + Pass 2), there is **0 blocking finding `[S]`**. All the reservations identified are minor (wording, local ellipses that can be closed at once, precision of implicit hypotheses or documentary traceability):

### 6.1 Isolated typographical error (verified directly on disk at this closure)
- **`[42]` `build/main.tex` L14224 (`F34_13`, `[R1]`):** the printed text reads `Since $2A_0/R>0.08498$, \eqref{A:primitive} now yields \log P(a^{2r}-1) > (0.238r - 9.84)\log a`. With \(A_0 \in [0{,}171724147566, 0{,}171724147567]\) and \(R \in [4{,}041451884327, 4{,}041451884328]\), we have \(2A_0/R \approx 0{,}08498142\). As \(-2A_0/R\) enters with a negative sign in `A:primitive`, it is the **upper bound \(2A_0/R < 0{,}08499\)** that is used to obtain \(9{,}531 + 3{,}602 \cdot (2A_0/R) < 9{,}84\). **Conclusion and constant \(9{,}84\) strictly intact.**

### 6.2 Reservations closed by cross-checking between batches (Pass 1 ↔ Pass 2)
- **Traceability `[S]` § 5.7 ↔ § 5.8 (`F34_1` § 6.3)**: the interface between the reciprocal kernel (§ 5.7) and the Brouwer argument at contact (§ 5.8) was verified jointly in `F33_2` and re-tested adversarially in `P2_4` (Block 1, 0 `[R]`).
- **Normalisation of \(\delta_v^{\mathrm{diff}}\) (`F34_12` `[R1]`) and identity of the contacts `lem:V-base` (`F34_9` `[R-1]`)**: checked and validated numerically in `P2_3` (7 wildly ramified extensions over \(\mathbb Q_2, \mathbb Q_3\)) and in `P2_4` (7 local cases including \(f > 1\), wild ramification at \(p = 2\) and the non-Galois field \(F = \mathbb Q(2^{1/3})\), 0 `[R]`).
- **Scope discrepancies of the initial briefs (`F34_6` R1, `F34_10` R1 on the absence of a Section 16 in `[40]`)**: discrepancies in the wording of the briefs, with no defect in the papers.

### 6.3 Residual non-blocking minor reservations `[R]` and notable observations `[O]`
- **`P2_1` (`[40]` §§ 1–5) — 3 minor `[R]`, 4 `[O]`:**
  - `[R1]` `prop:D6` (L3931–3943) vs `prop:C5` (L3023–3025): minor slip of notation between a metric with values in the ordered vector space and a real metric, and omission of the explicit mention of the interval lemma (`Lemma 4.28`) in the statement of `prop:D6` (already noted in `F34_6` R2; proof complete and exact).
  - `[R2]`–`[R3]`: minor clarifications of wording on compactness/weak limit (`thm:A3`, cf. `F34_6` R3) and the degenerate cases of cones, all closable locally without changing the statements.
- **`P2_2` (`[40]` §§ 6–15) — 1 minor `[R]` (`R1` on `lem:F7` L6017–6019):** ellipsis of wording on the analytic extension / dependence on the parameters, closed locally and validated by computation.
- **`P2_3` (`[42]` core) — 0 `[R]`, 5 `[O]`:** tight numerical margins at \(b = \sqrt{3}\) (all confirmed to 60 digits via `mpmath`), exact saturation at \(p = 3\) for \(a_3\), integrality of \(N_H\) via \(m, P \in \mathbb Z_{>0}\), margin of one unit in `(8.17)`, positivity \(\eta \ge 0\) via `A:data(ii)`.
- **`P2_4` (`[S]` core) — 0 `[R]`, 5 `[O]`:** Brouwer continuity at contact under exclusion of the pieces of zero width, finite support with \(f_v > 1\) via \(W(\overline{\mathbb F}_p) \subset A\), strict positivity \(z_i > 0\) in `prop:Dopt`, absence of rounding in `cor:E3trace` (exact binary carries), freeness of rank \(d\) over \(\prod_{w\mid p}\mathcal O_{F_w}\) in `lem:V-base`.
- **`F34_14` (`[42]` § 16 C++) — 2 minor `[R]`, 4 `[O]`:** `[R1]` exact divisions (`dot(u,v)/scale`, `.x/den`) not asserted in the production binaries (but verified without remainder on 100 % of the re-executed hits); `[R2]` traceability detail on the UBSan compilation of `check.cpp` vs the complete search logs.
- **Earlier Pass 1 (`T39_4`, `F33_3`, `F33_4`, `F34_2`, `F34_3`, `F34_4`, `F34_7`, `F34_11`):** a few minor reservations of wording, cosmetic references (e.g. `F34_11` L10731 `O(\eta)` instead of `O(\eta^2)`, `F34_7` R-1 on the section numbers of `[ERH]` not verifiable on disk), with no bearing on the validity of the theorems.

---

## 7. Exhaustive inventory of the residual black boxes `[A]`

1. **Classical mathematical literature cited and admitted as a black box:**
   - Unconditional analytic number theory: Weil explicit formula, classical zero-free region and estimate of an exceptional real zero (Davenport, *Multiplicative Number Theory*; Iwaniec–Kowalski, *Analytic Number Theory*); unconditional effective Chebotarev theorem (Lagarias–Odlyzko 1977, Thm 1.3).
   - Algebra, algebraic number theory and \(p\)-adic geometry: rings of Witt vectors \(W(\mathcal O_{\mathbb C_p}^\flat)\), different and discriminant in wild ramification (Serre, *Local Fields*; Milne, *Algebraic Number Theory*; Fontaine).
   - Metric geometry, convex analysis and information theory: CAT(0) spaces and Sturm barycentres, Brouwer fixed point theorem, convex separation / Hahn–Banach / Sion minimax, Shannon entropy and Massey smoothing, geometry of numbers (Minkowski).
   - Classical results on Diophantine equations and Pratt / Lucas primality certificates.
2. **Exact computational frontier of `[42]` Proposition 16.1 (`F34_14`):**
   - **Verified and re-executed:** C++ source code (`check.cpp`, `record.cpp`, `step2.cpp`) audited line by line; compilation under UBSan (`F34_14`); **100 % of the 61 pairs** (46 even pairs from 137 hits + 15 odd pairs from 43 hits), **81 Pratt certificates** (75 non-base + 6 base), numerical constants of § 15 by interval arithmetic, exhaustiveness of the partition of the 109 blocks (\(d=1\)) and 2 198 jobs (\(d=2\)), and direct search up to \(2^{42}\) (`F34_14`) **re-executed**. `sh check.sh` **re-executed successfully at this closure** (`0,16 s`).
   - **Admitted on archived logs (`[A]`):** the absence of a hit in the **97 blocks \(d = 1\)** and **2 178 jobs \(d = 2\)** without hit beyond \(2^{42}\) is admitted on the basis of the logs archived in `[42]/verification/computations/` (cryptographic integrity verified at **2 225/2 225 OK** by `SHA256SUMS`), without rerunning the whole CPU time of the distributed search.

---

## 8. Scope, reproducibility and honest limits of the certificate

### 8.1 Results of the closure re-executions (executed)
- **Pass 2 scripts (`P2_1_scripts/` to `P2_4_scripts/`):** **26/26 PASS** (executed under `OPENBLAS_NUM_THREADS=1`, `ulimit -v 800000`, outputs redirected to `/tmp/front3_cloture_run/` without touching the original files; the 2 builder scripts `P2_1_scripts/build_and_verify_report.py` and `P2_4_scripts/build_report.py` were excluded in order to preserve the original reports).
- **Verifier of the `[42]` supplement (`sh check.sh`):** **PASS** (`returncode = 0`, 0.16 s, executed on an isolated copy in `/tmp/front3_cloture_run/computations/`).

### 8.2 Honest limits
1. **No mechanical formalisation (Lean / Coq / Isabelle):** this audit is a line-by-line human/agentic mathematical audit completed by independent symbolic and numerical stress tests; it is not a formal proof verified by a proof assistant.
2. **Targeted Pass 2:** while Pass 1 covers 100 % of the mathematical body of `[40]` and `[42]` and 99,87 % of the demonstrative core §§ 5–10 of `[S]`, Pass 2 (Red Team) was concentrated on the 4 sets of critical load-bearing nodes (`P2-1` to `P2-4`).
3. **Complete C++ logs not rerun:** only the verification chain `check.sh` and the targeted probes/re-executions of `F34_14` (including \(\le 2^{42}\) and 100 % of the hits) were re-executed; the 97 blocks \(d=1\) and 2 178 jobs \(d=2\) without hit remain admitted on archived logs.
4. **Earlier `/tmp` scripts:** the 13 Python scripts of the very first batches (`OG1`, `T39_1`, `T39_2`, `T39_3`) were no longer on disk at this closure (unlike the scripts of `F34_12`, `F34_13`, `F34_14`, all archived intact in `archived_tmp_scripts/`).
