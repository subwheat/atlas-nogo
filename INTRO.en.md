## Atlas of no-go results
Julien Tournier, with Claude, Grok and Gemini. Version 0.1, 12 December 2026.

**What it is.** One record per test: the question, the fingerprint of the plan sealed before the computation, the control, the verdict, and the statement of Alpöge's archive that the test borders.

**Where it comes from.** Paper C was moving along quietly when Levent Alpöge announced his abc claim, treasure-hunt style: 41 statements in Lean, each ending in `sorry`. The announcement largely redirected the lab. The tests that follow look for what a numerical probe sees, or fails to see, around these statements.

**A concordance.** On 8 December, for paper A (DOI 10.5281/zenodo.25005963), Julien chose to normalise the Faltings height as h_F = −½ ln(area of E(C)), the convention of the LMFDB and of Faltings himself. On 12 December, Grok's audit of the official archive (statements_only.tar.gz, SHA-256 8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796) shows that statement 8, SzpiroConjectureSharp, defines faltingsHeightInt exactly this way. The ratios 2h_F/ln N of paper A can therefore be compared directly with that statement. This is a concordance of conventions, not a result: the statement's constant remains vacuous at our sizes. The same audit finds no proof in the 41 files (41 `sorry`), and hand-made definitions that are broadly faithful to the standard ones.

**What it is not.** The atlas borders the proofs; it does not fill them in. A dead test says that a probe sees nothing at that spot; it neither proves nor refutes any statement. The archive's constants are vacuous at our sizes.

**The three boxes.** (a) measurements on seeds or catalogues: statistics, not proofs. (b) exhaustive censuses: proofs of finite cases, almost all already known. (c) readings.

**The verdicts.** dead, undetermined, alive; for box (b): true (known) or true (possibly new). Verdicts are those of the sealed plan, reread after the audit of 11 December (narrower wording).

**Alpöge's statements** (numbering of M. Rubinstein's notes): 4 abc over Q; 7 Szpiro; 8 sharp Szpiro (Faltings height, Tamagawa); 9 height conjecture (Frey); 17 sharp Mordell (abc = genus 0, three points).

**Contributing.** By pull request, with a plan sealed before the computation and a replication. See CONTRIBUTING.md in the repository.
