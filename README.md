# Explicit height bounds for Fermat–Catalan triples

[FN1717](https://github.com/FN1717) · Research draft v0.1 · 15 December 2026

[中文研究稿](MANUSCRIPT.zh.md) · [Review status and corrections](REVIEW.md) · [Reproduction log](results.txt)

**Status — open for mathematical review.** This repository presents a proposed argument for the ten classical primitive triples of values and a set of executable checks. The central local height arguments and several dependencies still require independent review. No claim of priority or complete formal verification is made.

## What is being tested?

For positive coprime powers $a+b=c$ with exponents at least two whose reciprocal sum is less than one, the strong Fermat–Catalan question asks whether the ten known triples exhaust all **values**. We count a different power representation of the same integer only once.

After separating the cases covered by Beal’s theorem and consecutive powers, the draft treats a square and two signed powers. Write $X+Y=Z$, with $X=x^2$, $\lvert Y\rvert=y^p$, $\lvert Z\rvert=z^q$ and all absolute bases greater than one. Set $M=\max(X,\lvert Y\rvert,\lvert Z\rvert)$.

| Range | Proposed upper bound | Where to check |
|---|---|---|
| $p\ge 5$, $q\ge 7$ | $M<2^{99}$ | §§4–6, equations (6), (12)–(15) |
| $p=3$, $q=17$ | $M<2^{289}$ | §§7–8, equations (17)–(24) |
| $p=3$, odd $q\ge 19$ | $M<2^{247}$ | §§7–9, equations (17)–(25) |

The argument averages over a whole fiber of a rational map attached to a single proposed solution. The intended gain comes from matching ramification above the square and cube to their actual prime multiplicities. Verification of this step is the main review priority. The usual deduction of finiteness from abc appears separately in §12.

## Run the checks

Use Python 3.9 or later, standard library only. Run from the repository directory with assertions enabled. Each script runs offline. The last command performs the largest enumeration.

```sh
python3 -B identities.py
python3 -B bounds.py
python3 -B trace_sieve.py
python3 -B powers.py
```

* [identities.py](identities.py) checks the ten identities, primitivity, strict hyperbolicity and absence of duplicated values.
* [bounds.py](bounds.py) checks selected numerical inequalities with exact rational intervals, taking the local mathematical estimates as input.
* [trace_sieve.py](trace_sieve.py) recomputes the finite trace sieve and checks all 15 entries in [survivors.csv](survivors.csv) against the final local obstruction.
* [powers.py](powers.py) tests all three signs for 28,497,220,983 ordered power pairs below the first cutoff, using simultaneous residue masks. It also tests the factored even-base branch of §11.2.

A successful run certifies only the steps described in [REVIEW.md](REVIEW.md). The principal-ideal relations, local descent calculations for exponent 13, and full chart certificates for exponent 25 are outside this release.

## Context and attribution

Kika Zen-U Hotta has posted [a preprint claiming the same classification, Theorem 1.4](https://hexagonmath.org/pdf/2612.02415v1#page=2). That work was consulted. The degree-24 map in §7 agrees with Hotta’s cover P after inversion and exchange of target values. The draft gives the change of variables explicitly. We invite scrutiny of the cutoffs and cases treated by the computational reductions.

This work uses the [OpenAI mathematics release](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676), including its spectral height framework, and existing work on individual signatures. The manuscript cites the relevant results where they enter. OpenAI Codex substantially assisted the mathematical development, literature review, text, software and numerical checks. This is an author-posted research draft. No external endorsement is implied.

## 中文说明

本仓库发布费马–卡塔兰方程十组本原幂值分类的研究预稿及复算程序。重点是检验两组显式高度界能否把任意高度的候选归约到有限计算。稿件尚在独立复核中，不主张全球首证。请先阅读[复核边界及数值勘误](REVIEW.md)，再对照[中文全文](MANUSCRIPT.zh.md)和[实际输出](results.txt)。
