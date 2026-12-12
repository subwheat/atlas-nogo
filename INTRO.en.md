## Atlas of no-go results
Julien Tournier & AI. Version 0.1, 12 December 2026.

## Background
On 7 December 2026, Levent Alpöge posted an archive of 41 statements written in Lean, a language for formal proofs: abc, Szpiro, effective Mordell, Vojta, the extended Riemann hypothesis and more. Each file states a theorem and stops at the word `sorry`, which is how Lean marks a missing proof. The proofs are announced for later.

We were then in the middle of an exploratory paper, paper C, looking for bridges between arithmetic (Farey fractions, abc triples) and geometry. The archive changed our priorities. Rather than wait for the proofs, we looked at what a numerical experiment sees, or fails to see, around these statements.

## Why no-go results
A no-go, here, is an idea that was tested and gave nothing, or gave back only what was already known. Most ideas die. We keep them anyway: a dead test marks a place where there is no point looking, provided one states exactly what it could have seen.

Every record follows the same discipline. The plan is written and sealed by its SHA-256 fingerprint before the computation. The test has a control, a null model able to kill the idea. The verdict is the one the plan foresaw, and an independent replication is requested whenever possible.

Hence the name, sorry-abc: the atlas borders the `sorry`s; it does not fill them in. No test here proves or refutes a statement of the archive. Their constants are towers of exponentials, out of reach of any computation.

## A concordance
On 8 December, for paper A (DOI 10.5281/zenodo.25005963), Julien normalised the Faltings height as h_F = −½ ln(area of E(C)), the convention of the LMFDB and of Faltings. On 12 December, rereading the official archive (statements_only.tar.gz, SHA-256 8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796), we found that statement 8, SzpiroConjectureSharp, defines faltingsHeightInt the same way. The ratios 2h_F/ln N of paper A can therefore be compared directly with that statement. This is a concordance of conventions, not a result. The same reading finds no proof in the 41 files, and hand-made definitions broadly faithful to the standard ones.

## Reading a record
Three boxes. (a) Measurements on seeds or catalogues: statistics, not proofs. (b) Exhaustive censuses: proofs of finite cases, almost always already known. (c) Readings.

Verdicts are dead, undetermined or alive; for box (b), true (known) or true (possibly new). They were reread on 11 December and narrowed wherever the plan could not support as much. A test marked "in progress" has its plan sealed and published here before any result, which dates the idea.

Statement numbers follow M. Rubinstein's notes. The ones most often bordered: 4 (abc over Q), 7 (Szpiro), 8 (sharp Szpiro: Faltings height, Tamagawa), 9 (Frey's height conjecture) and 17 (sharp Mordell, of which abc is the genus-0, three-point case).

## Contributing
By pull request, with a plan sealed before the computation and a replication. See CONTRIBUTING.md in the repository.

The body of each record is in French for now; titles and verdicts are translated.
