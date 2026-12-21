# Front 3: audit of OpenAI's spectral preprint, and an application under [S]

Deposited on 20 December 2026. English translation of `README.md`. The French texts are the originals.

## What this folder contains

- `audit/`: the closure certificate of Front 3 (18 December 2026) and its integrity report. `FRONT3_CERTIFICAT_FINAL.en.md` is an English translation of the certificate.
- `papier/v1.1/`: the note "Lucas and spectral heights", 9 pages, with its status stated on page 1. French original and English translation (`.en.tex`, `.en.pdf`).
- `papier/v1.0/`: the version of 18 December as it was sealed, with its checking scripts and the two refereeing sheets (French only).

## The audited preprint

[S] OpenAI, *Absolute spectral height inequalities on the projective line*, 14 December 2026, 207 pp., repository `openai/math`. SHA-256 of the PDF: `ceb103a5340739235684658f612f1eeebae88ffa1ba492c72710cf0fd58598b1`. The PDF is not copied here.

The audit also follows the chain on which [S] depends: [42], [40], [39], [38] and [OGeometry] (titles and hashes in the certificate, § 2).

## Verdict of the audit

"Validated under identified black boxes", with no blocking finding, no circularity, and without ERH, RH or GRH entering the proofs as hypotheses.

## What the audit does not say

This audit is not a validation of [S]. Its limits:

- It was carried out by language models. No human referee is named.
- There is no Lean formalisation.
- Word-for-word coverage is uneven: 100 % of [40], 99.99 % of [42], 86 % of [S] (99.87 % of §§ 5 to 10), 53 % of [39], 2 % of [38].
- §§ 1 to 4 of [S] are audited by extracts only. That is where Theorem 3.3 and Corollary 3.5 are, which the note in `papier/` uses.
- 97 blocks and 2 178 C++ computations of [42] are admitted on their logs, without being rerun.
- 13 scripts of the first batches were no longer on disk at closure.
- The second, adversarial pass covers only 4 nodes.
- The 43 batch reports are not in this folder. The certificate gives their hashes.

## Why more is needed

Theorem 2.1 of [S] is very strong. According to our audit note of 15 December, taken with signed marks it would imply the Riemann hypothesis for the L-functions of quadratic characters. This is a consequence, not a hypothesis of [S]. One link of this deduction (a p-adic computation) was not certified separately. [S] itself cites [43], an OpenAI preprint on the extended Riemann hypothesis.

A statement of this strength calls for a much heavier verification than ours: refereeing by specialists, or formalisation.

## The note "Lucas and spectral heights"

Status: **under [S], audited at Front 3 (certificate attached)**. All its results are conditional on [S]. It postdates the audit, it has not been refereed independently and it is not formalised.

Only the constant of rank 8 (page 7) and the finite checks do not depend on [S]. They are replayed as follows, in `papier/v1.0/`:

    sha256sum -c SHA256.txt
    python3 -B verifier_spectral.py > nouveau.txt
    diff -u Controles.txt nouveau.txt

Replayed on 20 December 2026: identical output.

In the English translation of the note, the 479 formulas are identical to the French ones, apart from three words inside formulas. This was checked mechanically.

## Author and licence

Julien Tournier, independent researcher, France. ORCID 0009-0004-6298-7303.

Texts: CC BY 4.0. Code: MIT. The preprint [S] belongs to its authors.
