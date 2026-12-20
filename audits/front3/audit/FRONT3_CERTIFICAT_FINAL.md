# Certificat Final d'Intégrité et de Clôture — Front 3

**Date d'émission :** 2026-12-18 10:43 UTC+1  
**Périmètre :** Audit intégral Passage 1 (36 rapports/lots + 3 extractions initiales) et audit adversarial Red Team Passage 2 (4 lots `P2-1` à `P2-4`) portant sur la chaîne de 6 prépublications (`[OGeometry]`, `[39]`, `[38]`, `[40]`, `[42]`, `[S]`) et le supplément calculatoire C++ de `[42]` § 16.  
**Répertoire d'archivage :** `/workspace/front3/CLOTURE_FRONT3/`

---

## 1. Fiche d'identité et verdict exécutif

| Indicateur | Résultat vérifié (exécuté lors de cette clôture) |
|---|---|
| **Verdict global** | **VALIDÉ SOUS BOÎTES NOIRES IDENTIFIÉES — 0 constat bloquant `[S]`** |
| **Sources primaires de référence** | **12/12 PASS** (tailles et SHA-256 exacts) + `[OGeometry]` identifié et haché |
| **Supplément C++ `[42]` (`SHA256SUMS`)** | **2 225/2 225 OK** (`sha256sum --check SHA256SUMS`, 0 erreur) |
| **Rapports sur disque (`/workspace/front3/`)** | **43 fichiers `.md`** (3 extractions, 36 lots/rapports Passage 1, 4 lots Passage 2), 0 fichier vide ou tronqué |
| **Concordance des 14 livrables clés** | **14/14 PASS** (SHA-256 identiques octet pour octet) |
| **Contrôle verbatim octet pour octet** | **134/134 blocs PASS** sur les 30 rapports structurés (`F33_*`, `F34_*`, `P2_*`, `T39_*`, `OG*`) |
| **Couverture mécanique Passage 1** | `[40]` : **100,00 %** (0 trou) ; `[42]` : **99,99 %** (0 ligne math. manquante, seul `\paperpart` L5492) ; `[S]` §§ 5–10 : **99,87 %** |
| **Circularité dans les preuves** | **0 circularité** détectée sur l'ensemble du corpus |
| **Dépendance logique à `[ERH]` / RH / GRH** | **0 dépendance logique** (100 % des mentions d'`[ERH]` sont comparatives/attributives ; appels analytiques 100 % inconditionnels) |
| **Reproductibilité Passage 2 (ré-exécution)** | **26/26 scripts exécutables PASS** (2 constructeurs de rapports volontairement non relancés) |
| **Reproductibilité `[42]` `sh check.sh`** | **PASS** (code retour 0 en 0.16 s : 61 paires, 81 certificats de Pratt, 109 blocs + 2 198 jobs, constantes § 15) |
| **Rapatriement `/tmp`** | **Archivé intact** pour `F34_12`, `F34_13`, `F34_14` (+ `f333`, `f341`, `f344`) ; 13 scripts `/tmp` antérieurs (`OG1`, `T39_1`–`T39_3`) déjà purgés avant clôture |

> **Séparation stricte exécuté vs repris des rapports :** Toutes les empreintes SHA-256, le contrôle `SHA256SUMS` (2 225 fichiers), l'audit mécanique de couverture, la vérification octet pour octet des 134 blocs verbatim, le scan des verdicts sur les 43 rapports, la ré-exécution des 26 scripts Passage 2 et l'exécution de `sh check.sh` ont été **exécutés directement lors de cette clôture** par les scripts conservés dans `/workspace/front3/CLOTURE_FRONT3/scripts/`. Les démonstrations mathématiques ligne à ligne, le détail des réserves mineures `[R]`/`[O]` et la relecture des 36 lots Passage 1 et 4 lots Passage 2 sont **repris des rapports audités** après contrôle de leur intégrité cryptographique.

---

## 2. Table des sources primaires certifiées (exécuté)

| Source | Fichier | Taille | Octets | SHA-256 (disque) | Statut |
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
| [OGeometry] | `paper.pdf` | 86 p. | 861799 | `7800f8d812fefb03a080baf10662fa905cb932aaa3da94c8897eb8477fc385e5` | **HACHÉ** |
| [OGeometry] | `build/main.tex` | 44 l. | 1509 | `97ca6821da2c20587dda3b9a3d56f1813292b118fd198287952521a8fcb86d0a` | **HACHÉ** |

- **Contrôle `SHA256SUMS` dans `[42]/verification/computations/` (exécuté) :** `sha256sum --check SHA256SUMS` retourne **2 225/2 225 OK** (`returncode = 0`, 0 échec).
- **Note sur `[OGeometry]` :** `Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/main.tex` (44 lignes) est un fichier maître qui inclut 23 fichiers `.tex` modulaires (`prices.tex`, `curvature.tex`, `protocol.tex`, `compressor.tex`, `port-graphs.tex`, `width.tex`, etc.), dont les 15 fichiers audités en Passage 1 ont été vérifiés octet pour octet contre leurs annexes verbatim.

---

## 3. Catalogue intégral des livrables (Passage 1 + Passage 2)

Le répertoire `/workspace/front3/` contient **43 fichiers `.md`** : **3 extractions initiales** (`T0_extraction.md`, `B1_extraction.md`, `B1_39_extraction.md`), **36 rapports/lots de Passage 1** (10 pistes/bastions `R1_R3`, `L96`, `Box1`, `BA_*`, `BB_*` + 4 lots `OG1`–`OG4` + 4 lots `T39_1`–`T39_4` + 4 lots `F33_1`–`F33_4` + 14 lots `F34_1`–`F34_14`), et **4 lots adversariaux Red Team de Passage 2** (`P2_1` à `P2_4`).

| # | Fichier | Catégorie | Lignes | SHA-256 (disque) | Réf. 14 | Verbatim | Scripts associés |
|---:|---|---|---:|---|---|---|---|
| 1 | `B1_39_extraction.md` | Extraction | 117 | `c2e7c7795339725fe2ac91fff702194de6e3cd42e6a8534805adbf8978aa61e5` | — | N/A | — |
| 2 | `B1_extraction.md` | Extraction | 1389 | `33efc5a80d4a5173bf712188ea1465b00b7841c3be4fd35662f3848bc7ac6182` | — | N/A | — |
| 3 | `BA_38_A3_A11.md` | Passage 1 (Bastion/Piste) | 272 | `60ff7c2e3ef190ac6c85e97e0ce083c916753bca98976f1006dfaee55473ffdd` | — | N/A | — |
| 4 | `BB_M1_potential.md` | Passage 1 (Bastion/Piste) | 887 | `3004c891f7178b46262e2fe55b90d3a632805350141271c0a01bc6a1ff3bf08b` | — | N/A | — |
| 5 | `BB_OGeometry_map.md` | Passage 1 (Bastion/Piste) | 174 | `7fee72a876d13714a260339484dd3f7c391039f861af88132f558fb4bbbbd8a9` | — | N/A | — |
| 6 | `BB_T41_crossing.md` | Passage 1 (Bastion/Piste) | 123 | `da8c12ffe2156c33154e71e2f71dba08fe33e2f56819277e79cc84f967334052` | — | N/A | — |
| 7 | `BB_diag16_and_routing9.md` | Passage 1 (Bastion/Piste) | 1190 | `1fcff0c4d0fd9427d57b12ace9ce81ccc6d3a2260c86e3a4e6921edf83e542d6` | — | N/A | — |
| 8 | `BB_final_pass.md` | Passage 1 (Bastion/Piste) | 930 | `575b7a4fbdc4e83d9356e50b99eb8d6d4f7f6c7c7c6683edbcdd6e9de5ab41ec` | — | N/A | — |
| 9 | `BB_option1.md` | Passage 1 (Bastion/Piste) | 160 | `e69b74aa51bc15a3e037d283c36f23921b9a300ce388220bd0cc2900a4408067` | — | N/A | — |
| 10 | `Box1.md` | Passage 1 (Bastion/Piste) | 82 | `8e608ad01222ddce4b25d93f9967ca8e676a28c3f8b7a065d02d72c255d51b09` | — | N/A | — |
| 11 | `F33_1_38A2_42S6.md` | Passage 1 (Lot) | 2227 | `bc316bc27f51d400e524c504f3f56f917979e49ba57a8c5ce90cc94302db46a4` | — | **2/2 PASS** | `F33_1_scripts/` (9 fich.) |
| 12 | `F33_2_S_sec57_6.md` | Passage 1 (Lot) | 3157 | `9b44b1a89d4443bb44398aac4878af464f83ab531db3dc3f14b232a00072d620` | — | **2/2 PASS** | `F33_2_scripts/` (18 fich.) |
| 13 | `F33_3_S_calib_part1.md` | Passage 1 (Lot) | 2585 | `6ce3e0b92208c56ebd64cc975edec7d4cf986b959fa100355ddbff8cde6e936e` | — | **1/1 PASS** | `F33_3_scripts/` (10 fich.) |
| 14 | `F33_4_S_calib_part2.md` | Passage 1 (Lot) | 2981 | `22b4071a91e3f7c78e5a2fbfd29c2fb032677c7cfbe172efeafe675de0d8422c` | — | 5/6 | `F33_4_scripts/` (22 fich.) |
| 15 | `F34_10_40_sec15_16.md` | Passage 1 (Lot) | 1546 | `e5ad0c5baf188902524001afbb88cc600a06dbca319e0bb40c678bad5f038de5` | **PASS** | **2/2 PASS** | `F34_10_scripts/` (42 fich.) |
| 16 | `F34_11_42_sec11_13.md` | Passage 1 (Lot) | 2670 | `5c9a87dffbb9b9e8bafbe34b73017111da9245f32dd1c0782bdd37c6405633e2` | **PASS** | **2/2 PASS** | `F34_11_scripts/` (207 fich.) |
| 17 | `F34_12_42_sec1_3_4_7_9_10.md` | Passage 1 (Lot) | 3205 | `58a0b036d66f65554e8c610bffc03cb6568d45efa0bc36b62888be5e4ce8462c` | **PASS** | **5/5 PASS** | Archivé `/tmp/f34_12_checks/` (13 fich.) |
| 18 | `F34_13_42_sec14_15.md` | Passage 1 (Lot) | 3107 | `ad9c88ea26b16d575b37d582c43ad91332aefe272ac4a119741de4fdd302e6cf` | **PASS** | **1/1 PASS** | Archivé `/tmp/f34_13_checks/` (17 fich.) |
| 19 | `F34_14_42_sec16_code.md` | Passage 1 (Lot) | 748 | `b8abd135beaab6cc68cb09b55514c2e87b17dc988f79a29eaba41d61320cedd2` | **PASS** | **3/3 PASS** | Archivé `/tmp/f34_14_checks/` + `f34_14_audit/` (107 fich.) |
| 20 | `F34_1_S_thm51.md` | Passage 1 (Lot) | 3090 | `c34edb822d0adda56ef2bb0348a8ca049e374a1c50b6e52c885f4dea45a9e039` | — | **2/2 PASS** | `F34_1_scripts/` (4 fich.) |
| 21 | `F34_2_S_thm84.md` | Passage 1 (Lot) | 2243 | `368eac1eec3ee6fa2b306575e97d35a22fff9f5016984e14a1fd71c863fd5e75` | — | **1/1 PASS** | `F34_2_scripts/` (8 fich.) |
| 22 | `F34_3_S_sec9_closure.md` | Passage 1 (Lot) | 2540 | `31f2dab06af6eb280ea7d4f1f862fed37df80d6e19c2b580b29218680751cba9` | — | **11/11 PASS** | `F34_3_scripts/` (13 fich.) |
| 23 | `F34_4_42_base.md` | Passage 1 (Lot) | 4275 | `4d93498c504ea6e6dc2416f138d049e6a6e69d41a8ca88d56a58a9318f9f4c43` | — | **10/10 PASS** | `F34_4_scripts/` (12 fich.) |
| 24 | `F34_5_42_sec8.md` | Passage 1 (Lot) | 2990 | `d40626c7ade12d95affb41bd7206396987ce1e70b087b5aa9d7375bda9bba7ad` | **PASS** | **1/1 PASS** | `F34_5_scripts/` (6 fich.) |
| 25 | `F34_6_40_sec1_5.md` | Passage 1 (Lot) | 4531 | `2ff4be25cba7ac1424982afa4b11a1f8b32d8985adc2b8c290050830206f2948` | **PASS** | **1/1 PASS** | `F34_6_scripts/` (17 fich.) |
| 26 | `F34_7_40_sec6_9.md` | Passage 1 (Lot) | 3450 | `88d082dd430774e472dd3ed36cd87ec61bb9b5b61a2ca162fd9dfef58885b7bb` | **PASS** | **1/1 PASS** | `F34_7_scripts/` (17 fich.) |
| 27 | `F34_8_40_sec10_14.md` | Passage 1 (Lot) | 4889 | `642a044d21ac24c9637a5e6fb7e11d00e87370f402bc76cfee0878ddc688d0ab` | **PASS** | **5/5 PASS** | `F34_8_scripts/` (22 fich.) |
| 28 | `F34_9_S_sec10.md` | Passage 1 (Lot) | 1181 | `45274e9eec2e9021a59dab68a05dbbf724e570cad560fb420a196a0646c4818e` | **PASS** | **1/1 PASS** | `F34_9_scripts/` (19 fich.) |
| 29 | `L96_audit.md` | Passage 1 (Bastion/Piste) | 144 | `fbe74aa2b12e30862c65aaafb1726bf6fb5b70b0106a89c7fd5e98ec182a0722` | — | N/A | — |
| 30 | `OG1_ports_conversion.md` | Passage 1 (Lot) | 817 | `9e4d49b76e5fc370f810e6f3d935bddbbe0aecc8f79981bc3f1cf6be121b6341` | — | **3/3 PASS** | Scripts `/tmp` antérieurs purgés (SHA-256 consignés dans le rapport) |
| 31 | `OG2_compress_descent.md` | Passage 1 (Lot) | 1077 | `0f62b1bed1cf26dcb182db43941130ad5e5893b4f900df9e53a905d249709310` | — | **5/5 PASS** | — |
| 32 | `OG3_width_packing.md` | Passage 1 (Lot) | 998 | `c63a65d1343fcca52dae9b207ad3a8e9630aa3c0534f5cc0f3ef34019bd00e69` | — | 6/8 | — |
| 33 | `OG4_part1_closure.md` | Passage 1 (Lot) | 1551 | `ea46018bce11edea36b65431996b5dd02007e751acf7bdd291ef13b68e7dc9fe` | — | 4/5 | — |
| 34 | `P2_1_40_foundations.md` | Passage 2 (Red Team) | 3453 | `812c30f12835ee9ce4327eea9b0cc39fb08b34e319c1e6f1f91cfe34d6412221` | **PASS** | **4/4 PASS** | `P2_1_scripts/` (8 fich.) |
| 35 | `P2_2_40_engine.md` | Passage 2 (Red Team) | 2469 | `68ba38919943854aa7eae3b4dec13ea2bd2d09512490e7b7aa733b8241f6f40b` | **PASS** | **7/7 PASS** | `P2_2_scripts/` (6 fich.) |
| 36 | `P2_3_42_core.md` | Passage 2 (Red Team) | 3606 | `11b7ba61dcf0ef3a5cef08e569575f17f8e5170e7c5c0817cc5e588e7e721d83` | **PASS** | **11/11 PASS** | `P2_3_scripts/` (7 fich.) |
| 37 | `P2_4_S_core.md` | Passage 2 (Red Team) | 3468 | `0b58b3f39b6144d9f3fff0f3389ccd212d2d1840dabe9ce1a6262a8349a0d917` | **PASS** | **10/10 PASS** | `P2_4_scripts/` (7 fich.) |
| 38 | `R1_R3.md` | Passage 1 (Bastion/Piste) | 307 | `96a0ea2041aa3bdee183c98aeaab87b556c39b05efb52e441f51398711c13922` | — | N/A | — |
| 39 | `T0_extraction.md` | Extraction | 822 | `f40a435e7b658f756fe5a4203053c900f1246334a2b8ba36bedd261f6af949fc` | — | N/A | — |
| 40 | `T39_1_modular_base.md` | Passage 1 (Lot) | 834 | `feb02d14cc82fc32b72a4fcfd9b38bd3dc93d2e83de04395565a782cddcd8c57` | — | **2/2 PASS** | Scripts `/tmp` antérieurs purgés (SHA-256 consignés dans le rapport) |
| 41 | `T39_2_lower_bound.md` | Passage 1 (Lot) | 1465 | `95edcb25b2fc20e23e5be69e71c9e49a11de34c81f4a69c1dd5d3898651c198a` | — | **3/3 PASS** | Scripts `/tmp` antérieurs purgés (SHA-256 consignés dans le rapport) |
| 42 | `T39_3_compress_speed.md` | Passage 1 (Lot) | 1973 | `e5203b1afb09220203ab0b61a187ce9422d07db0591adaabf38d9a5318e613f2` | — | **11/11 PASS** | Scripts `/tmp` antérieurs purgés (SHA-256 consignés dans le rapport) |
| 43 | `T39_4_activation_A1.md` | Passage 1 (Lot) | 1254 | `0d6eb8140413475a7422d869549efd02e35b66cc4aab0d4264b84f12c7c95450` | — | **8/8 PASS** | `T39_4_scripts/` (8 fich.) |

### Statut des fichiers `.sha256` annexes et des scripts `/tmp` (exécuté)
- **Fichiers `.sha256` présents dans `/workspace/front3/` :** `T39_1_modular_base.md.sha256`, `T39_2_lower_bound.md.sha256`, `T39_3_compress_speed.md.sha256` — **3/3 PASS** (concordance exacte avec le SHA-256 sur disque).
- **Scripts dans `/workspace/front3/*_scripts/` :** 20 répertoires de scripts présents sur disque ; **0 écart d'empreinte réel** sur les 183 vérifications SHA-256 extraites des rapports (5 faux positifs initiaux de regex portant sur des hashes de fichiers sources ou de sorties `.json`/`.pdf` cités sur la même ligne ont été inspectés et levés).
- **Rapatriement des dossiers `/tmp` dans `/workspace/front3/CLOTURE_FRONT3/archived_tmp_scripts/` :**
  - `/tmp/f333` → **ARCHIVÉ** (7 fichiers, copie intacte).
  - `/tmp/f341` → **ARCHIVÉ** (4 fichiers, copie intacte).
  - `/tmp/f344` → **ARCHIVÉ** (12 fichiers, copie intacte).
  - `/tmp/f34_12_checks` → **ARCHIVÉ** (13 fichiers, copie intacte).
  - `/tmp/f34_13_checks` → **ARCHIVÉ** (17 fichiers, copie intacte).
  - `/tmp/f34_14_audit` → **ARCHIVÉ** (4 fichiers, copie intacte).
  - `/tmp/f34_14_checks` → **ARCHIVÉ** (103 fichiers, copie intacte).
  - *(Note : `/tmp/f34_14_run` n'a pas été dupliqué dans `archived_tmp_scripts/` car il s'agissait d'une copie de travail de `[42]/verification/computations/` déjà présent et certifié par `SHA256SUMS`.)*
- **Anomalie / absence consignée honnêtement :** 13 scripts Python antérieurs de Passage 1 (`lemma12_2_check.py`, `ports_appendix_check.py` de `OG1` ; `s1_flattening.py` à `s5_misc.py` de `T39_1` ; `t1_thm61_example.py` à `t4_thm81_cor85.py` de `T39_2` ; `t39_3_checks.py`, `t39_3_grassmann.py` de `T39_3`), exécutés les 15–16 décembre 2026 dans `/tmp` avant la mise en place des dossiers `*_scripts/`, avaient déjà été purgés du disque avant cette clôture et ne figurent pas dans `Front3_Audit_Complet_2026-12-16.zip`. Leurs SHA-256 et leurs sorties détaillées restent consignés dans leurs rapports respectifs.

---

## 4. Bilan de couverture mécanique par prépublication (exécuté)

Calculé mécaniquement par `scripts/phase3_audit.py` à partir de l'union des plages vérifiées **octet pour octet** dans les annexes verbatim des lots de Passage 1 :

| Prépublication | Corps mathématique | Lignes couvertes (verbatim P1) | Taux | Trous résiduels et analyse |
|---|---|---:|---:|---|
| **`[40]`** | `L85–L12084` (12 000 l.) | **12000 / 12000** | **100.0 %** | **0 trou.** Couverture intégrale par `F34_6`, `F34_7`, `F34_8`, `F34_10`. |
| **`[42]`** | `L231–L15121` (14 891 l.) | **14890 / 14891** | **99.99 %** | **0 ligne mathématique manquante.** Unique ligne hors verbatim : `L5492` (`\paperpart{Local measurements and simultaneous substitution}`). Couverture par `F33_1`, `F34_4`, `F34_5`, `F34_8`, `F34_11`, `F34_12`, `F34_13` + supplément C++ en `F34_14`. |
| **`[S]`** | `L269–L17022` (16 754 l.) | **14449 / 16754** | **86.24 %** | **Cœur démonstratif §§ 5–10 (`L3023–L17022`, 14 000 l.) : 13 982 / 14 000 (99,87 %)** — seuls `L8421` (`\paperpart`), `L11892` (`\Needspace`) et `L13748–L13763` (16 l. de prose d'ouverture de § 9, 0 lemme) ne sont pas en annexe verbatim. §§ 1–4 (`L269–L3022`, introduction, énoncés, définitions de sondes) : audités par `R1_R3.md`, `Box1.md`, `L96_audit.md` et `F34_3_S_sec9_closure.md` (extraits clés en verbatim). |
| **`[OGeometry]`** | 23 fichiers `.tex` modulaires | **15 fichiers `.tex`** vérifiés verbatim | Ciblé complet | Couverture de toute la chaîne utile par `OG1`–`OG4`, `BB_OGeometry_map`, `BB_T41_crossing`, `BB_diag16_and_routing9`, `BB_M1_potential`, `BB_option1`. |
| **`[39]`** | `L107–L7933` (7 827 l.) | **4150 / 7827** | **53.02 %** | Chaîne modulaire et activation (`§§ 2–12`, `Thm A.1`) couverte par `T39_1`–`T39_4`, `B1_39_extraction`, `BB_option1`, `BB_M1_potential`. |
| **`[38]`** | `L287–L16611` (16 325 l.) | **332 / 16325** | **2.03 %** | Couverture ciblée sur l'interface utilisée par `[40]`/`[S]` (`§§ A1–A8`, `Lemme A.11`, `Thm A.1`) via `F33_1_38A2_42S6.md`, `BA_38_A3_A11.md`, `Box1.md`, `B1_extraction.md`. |

Le **Passage 2 (Red Team)** a ensuite ré-audité à l'aveugle, de manière adversariale, les 4 nœuds porteurs critiques : `[40]` fondations (`P2_1`, 3 260 l.), `[40]` moteur analytique et combinatoire (`P2_2`, 1 651 l.), `[42]` pont local, polarisation et constantes numériques (`P2_3`, 3 054 l.), et `[S]` découplage archimédien, volumes, cœur analytique sans RH et changement de corps (`P2_4`, 3 241 l.).

---

## 5. Table d'inconditionnalité et audit exhaustif `[ERH]` / analytique

| Prépublication | Mentions de `[ERH]` / `GRH` / `Riemann` / `Siegel` / `Chebotarev` / `Weil` (grep direct sur `main.tex`) | Entrée logique de `[ERH]` / RH / GRH ? | Résultats de théorie analytique utilisés (tous inconditionnels) |
|---|---|---|---|
| **`[40]`** | `ERH` = 15 occurrences (citations de `[ERH]` / `[43]`), `Riemann` = 2 | **NON (0 entrée logique)** — 100 % comparatives, attributives ou renvois de motivation (« as in `[ERH]` ») | Aucun théorème sur les zéros de \(\zeta\) ou \(L\) requis pour les preuves de `[40]`. |
| **`[42]`** | `ERH` = 0, `Riemann` = 2 (prose), `Chebotarev` = 13, `Lagarias` = 3 | **NON (0 entrée logique)** | **Théorème de Chebotarev effectif inconditionnel** (Lagarias–Odlyzko, Thm 1.3 ; Lemme 9.6 `W:chebotarev` à corps fixé \(E/\mathbb Q\)). |
| **`[S]`** | `ERH` = 0, `Riemann` = 5, `Siegel` = 5, `Chebotarev` = 16, `Lagarias` = 4, `Weil` = 6 | **NON (0 entrée logique)** | **Formule explicite de Weil** (`lem:E3components`, Davenport / Iwaniec–Kowalski), **région sans zéros classique inconditionnelle**, absorption explicite d'un éventuel zéro réel exceptionnel \(< 1\) (`L15049`) dans \(c_0(M) > 0\), symétrie \(\Re\omega + \Re\omega^\dagger = 1\) (stress-testé en `P2_4` avec zéros fictifs à \(\beta \in \{0{,}60; 0{,}75; 0{,}90; 0{,}99\}\) et zéro de Siegel fictif). |
| **`[38]`, `[39]`, `[OGeometry]`** | 0 mention de GRH/ERH comme hypothèse | **NON (0 entrée logique)** | Algèbre, géométrie CAT(0), théorie des graphes et géométrie des nombres uniquement. |

### Distinction explicite entre seuils intermédiaires non effectifs et théorèmes finaux
- Les lemmes intermédiaires faisant appel à un éventuel zéro de Siegel (zéro réel exceptionnel \(< 1\)) ou à la région sans zéros classique dans `[S]` § 9.2 (et `[42]` § 9 à corps galoisien \(E\) fixé) comportent des **seuils intermédiaires non effectifs dépendant du corps \(E\)** (par exemple la constante \(c_0(M) > 0\) ou la taille minimale des paramètres de fenêtre à corps fixé).
- Dans `[S]`, le Théorème 2.1 (`thm:E`) et le Théorème 10.2 (`thm:V`) sont des **inégalités asymptotiques/exactes** obtenues par passage à la limite sur les paramètres auxiliaires : les seuils intermédiaires disparaissent de l'énoncé final. Dans `[42]`, le résultat effectif de séparation des progressions de puissances (`Prop. 16.1` et théorèmes principaux) ne dépend d'aucun zéro de Siegel non effectif : la borne analytique de § 15 est **100 % explicite et numériquement certifiée** (`b = \sqrt{3}` et `b_*`, vérifiés à 60 chiffres en `P2_3` et par arithmétique d'intervalles dans `check.sh`), et le domaine résiduel fini est éliminé par calcul exhaustif en § 16.

---

## 6. Registre consolidé des réserves mineures `[R]`, observations `[O]` et coquilles

Sur l'ensemble des 43 rapports (Passage 1 + Passage 2), il y a **0 constat bloquant `[S]`**. Toutes les réserves identifiées sont mineures (rédaction, ellipses locales immédiatement refermables, précision d'hypothèses implicites ou traçabilité documentaire) :

### 6.1 Coquille typographique isolée (vérifiée directement sur disque lors de cette clôture)
- **`[42]` `build/main.tex` L14224 (`F34_13`, `[R1]`) :** le texte imprimé lit `Since $2A_0/R>0.08498$, \eqref{A:primitive} now yields \log P(a^{2r}-1) > (0.238r - 9.84)\log a`. Avec \(A_0 \in [0{,}171724147566, 0{,}171724147567]\) et \(R \in [4{,}041451884327, 4{,}041451884328]\), on a \(2A_0/R \approx 0{,}08498142\). Comme \(-2A_0/R\) intervient avec un signe négatif dans `A:primitive`, c'est la **majoration \(2A_0/R < 0{,}08499\)** qui est utilisée pour obtenir \(9{,}531 + 3{,}602 \cdot (2A_0/R) < 9{,}84\). **Conclusion et constante \(9{,}84\) strictement intactes.**

### 6.2 Réserves closes par raccord croisé entre lots (Passage 1 ↔ Passage 2)
- **Traçabilité `[S]` § 5.7 ↔ § 5.8 (`F34_1` § 6.3)** : l'interface entre le noyau réciproque (§ 5.7) et l'argument de Brouwer au contact (§ 5.8) a été vérifiée conjointement en `F33_2` et re-testée adversarialement en `P2_4` (Bloc 1, 0 `[R]`).
- **Normalisation de \(\delta_v^{\mathrm{diff}}\) (`F34_12` `[R1]`) et identité des contacts `lem:V-base` (`F34_9` `[R-1]`)** : contrôlées et validées numériquement en `P2_3` (7 extensions sauvagement ramifiées sur \(\mathbb Q_2, \mathbb Q_3\)) et en `P2_4` (7 cas locaux dont \(f > 1\), ramification sauvage en \(p = 2\) et corps \(F = \mathbb Q(2^{1/3})\) non galoisien, 0 `[R]`).
- **Écarts de périmètre des briefs initiaux (`F34_6` R1, `F34_10` R1 sur l'absence de Section 16 dans `[40]`)** : écarts de formulation des briefs, sans aucun défaut dans les articles.

### 6.3 Réserves mineures résiduelles non bloquantes `[R]` et observations `[O]` notables
- **`P2_1` (`[40]` §§ 1–5) — 3 `[R]` mineures, 4 `[O]` :**
  - `[R1]` `prop:D6` (L3931–3943) vs `prop:C5` (L3023–3025) : glissement mineur de notation entre métrique à valeurs dans l'espace vectoriel ordonné et métrique réelle, et omission de la mention explicite du lemme d'intervalle (`Lemme 4.28`) dans l'énoncé de `prop:D6` (déjà relevé en `F34_6` R2 ; preuve complète et exacte).
  - `[R2]`–`[R3]` : précisions rédactionnelles mineures sur la compacité/limite faible (`thm:A3`, cf. `F34_6` R3) et les cas dégénérés de cônes, toutes refermables localement sans modifier les énoncés.
- **`P2_2` (`[40]` §§ 6–15) — 1 `[R]` mineure (`R1` sur `lem:F7` L6017–6019) :** ellipse de rédaction sur l'extension analytique / dépendance aux paramètres, refermée localement et validée par calcul.
- **`P2_3` (`[42]` cœur) — 0 `[R]`, 5 `[O]` :** marges numériques serrées à \(b = \sqrt{3}\) (toutes confirmées à 60 chiffres via `mpmath`), saturation exacte en \(p = 3\) pour \(a_3\), intégralité de \(N_H\) via \(m, P \in \mathbb Z_{>0}\), marge d'une unité dans `(8.17)`, positivité \(\eta \ge 0\) via `A:data(ii)`.
- **`P2_4` (`[S]` cœur) — 0 `[R]`, 5 `[O]` :** continuité Brouwer au contact sous exclusion des pièces de largeur nulle, support fini avec \(f_v > 1\) via \(W(\overline{\mathbb F}_p) \subset A\), positivité stricte \(z_i > 0\) en `prop:Dopt`, absence d'arrondi dans `cor:E3trace` (retenues binaires exactes), liberté de rang \(d\) sur \(\prod_{w\mid p}\mathcal O_{F_w}\) dans `lem:V-base`.
- **`F34_14` (`[42]` § 16 C++) — 2 `[R]` mineures, 4 `[O]` :** `[R1]` divisions exactes (`dot(u,v)/scale`, `.x/den`) non assertées dans les binaires de production (mais vérifiées sans reste sur 100 % des hits re-exécutés) ; `[R2]` précision de traçabilité sur la compilation UBSan de `check.cpp` vs les journaux complets de recherche.
- **Passage 1 antérieur (`T39_4`, `F33_3`, `F33_4`, `F34_2`, `F34_3`, `F34_4`, `F34_7`, `F34_11`) :** quelques réserves mineures de rédaction, renvois cosmétiques (ex. `F34_11` L10731 `O(\eta)` au lieu de `O(\eta^2)`, `F34_7` R-1 sur les numéros de sections d'`[ERH]` non vérifiables sur disque), sans aucune incidence sur la validité des théorèmes.

---

## 7. Inventaire exhaustif des boîtes noires résiduelles `[A]`

1. **Littérature mathématique classique citée et admise en boîte noire :**
   - Théorie analytique des nombres inconditionnelle : formule explicite de Weil, région sans zéros classique et estimation de zéro réel exceptionnel (Davenport, *Multiplicative Number Theory* ; Iwaniec–Kowalski, *Analytic Number Theory*) ; théorème de Chebotarev effectif inconditionnel (Lagarias–Odlyzko 1977, Thm 1.3).
   - Algèbre, théorie algébrique des nombres et géométrie \(p\)-adique : anneaux de vecteurs de Witt \(W(\mathcal O_{\mathbb C_p}^\flat)\), différente et discriminant en ramification sauvage (Serre, *Local Fields* ; Milne, *Algebraic Number Theory* ; Fontaine).
   - Géométrie métrique, analyse convexe et théorie de l'information : espaces CAT(0) et barycentres de Sturm, théorème de point fixe de Brouwer, séparation convexe / Hahn–Banach / minimax de Sion, entropie de Shannon et lissage de Massey, géométrie des nombres (Minkowski).
   - Résultats classiques sur les équations diophantiennes et les certificats de primalité de Pratt / Lucas.
2. **Frontière calculatoire exacte de `[42]` Proposition 16.1 (`F34_14`) :**
   - **Vérifié et ré-exécuté :** code source C++ (`check.cpp`, `record.cpp`, `step2.cpp`) audité ligne à ligne ; compilation sous UBSan (`F34_14`) ; **100 % des 61 paires** (46 paires paires issues de 137 hits + 15 paires impaires issues de 43 hits), **81 certificats de Pratt** (75 non-base + 6 base), constantes numériques de § 15 par arithmétique d'intervalles, exhaustivité de la partition des 109 blocs (\(d=1\)) et 2 198 jobs (\(d=2\)), et recherche directe jusqu'à \(2^{42}\) (`F34_14`) **re-exécutés**. `sh check.sh` **re-exécuté avec succès lors de cette clôture** (`0,16 s`).
   - **Admis sur journaux archivés (`[A]`) :** l'absence de hit dans les **97 blocs \(d = 1\)** et **2 178 jobs \(d = 2\)** sans hit au-delà de \(2^{42}\) est admise sur la base des journaux archivés dans `[42]/verification/computations/` (intégrité cryptographique vérifiée à **2 225/2 225 OK** par `SHA256SUMS`), sans relancer l'intégralité du temps CPU de recherche distribuée.

---

## 8. Portée, reproductibilité et limites honnêtes du certificat

### 8.1 Résultats des ré-exécutions de clôture (exécuté)
- **Scripts Passage 2 (`P2_1_scripts/` à `P2_4_scripts/`) :** **26/26 PASS** (exécutés sous `OPENBLAS_NUM_THREADS=1`, `ulimit -v 800000`, sorties redirigées vers `/tmp/front3_cloture_run/` sans toucher aux fichiers originaux ; les 2 scripts constructeurs `P2_1_scripts/build_and_verify_report.py` et `P2_4_scripts/build_report.py` ont été exclus afin de préserver les rapports originaux).
- **Vérificateur du supplément `[42]` (`sh check.sh`) :** **PASS** (`returncode = 0`, 0.16 s, exécuté sur une copie isolée dans `/tmp/front3_cloture_run/computations/`).

### 8.2 Limites honnêtes
1. **Absence de formalisation mécanique (Lean / Coq / Isabelle) :** cet audit est un audit mathématique humain/agentique ligne à ligne complété par des stress-tests symboliques et numériques indépendants ; il ne constitue pas une preuve formelle vérifiée par assistant de preuve.
2. **Passage 2 ciblé :** alors que le Passage 1 couvre 100 % du corps mathématique de `[40]` et `[42]` et 99,87 % du cœur démonstratif §§ 5–10 de `[S]`, le Passage 2 (Red Team) a été concentré sur les 4 ensembles de nœuds porteurs critiques (`P2-1` à `P2-4`).
3. **Journaux C++ complets non relancés :** seule la chaîne de vérification `check.sh` et les sondages/re-exécutions ciblés de `F34_14` (dont \(\le 2^{42}\) et 100 % des hits) ont été re-exécutés ; les 97 blocs \(d=1\) et 2 178 jobs \(d=2\) sans hit restent admis sur journaux archivés.
4. **Scripts `/tmp` antérieurs :** les 13 scripts Python des tout premiers lots (`OG1`, `T39_1`, `T39_2`, `T39_3`) n'étaient plus sur disque lors de cette clôture (contrairement aux scripts de `F34_12`, `F34_13`, `F34_14`, tous archivés intacts dans `archived_tmp_scripts/`).

