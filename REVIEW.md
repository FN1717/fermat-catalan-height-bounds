# Review status and corrections

v0.1 · 2026-12-15 · [Manuscript](MANUSCRIPT.zh.md) · [Overview](README.md)

## What the checks establish

| Manuscript | Reproduced here | Assumptions or open review items |
|---|---|---|
| §1 | Ten distinct, primitive identities | Exhaustion requires the subsequent arguments |
| §§4–5 | Numerical gains in (6), the four constants in (8), and four upper bounds from (15) | Applicability of the spectral comparison, all local charts, paired frequencies, rational marks and weight increments |
| §6 | Full reverse enumeration below the proposed bound | The mathematical height bound (1) |
| §7 | The numerical endpoints of (17) and (23) and selected gains | Contact estimates at 2 and 3, the full fiber, nonrationality and small-prime losses |
| §8 | Every prime from 17 through 107, both signs of the final power, all seven stated curves and four twist classes | The reduction to those curves, modular congruences and removal of powers supported on 2 and 3 |
| §9 | The numerical implication of (25) and the height bound for the parameter cutoff | Edwards parametrization, 54 chart inequalities, reconstruction and enumeration of the forms |
| §10 | Summary tables only | Jaswal’s theorem D, the Hecke input, class group relations and Selmer calculations |
| §11 | The signed odd-exponent enumeration in the even-base branch | Reductions to cited small signatures and extension of the height bound to the factored terms including a unit |
| §12 | Separate background argument | The standard abc implication only gives finiteness here |

## Numerical corrections relative to the working notes

A lower bound rounded upward can invalidate a strict inequality. The public draft rounds the following values downward. The exact fraction comparisons in [bounds.py](bounds.py) still imply the required rates.

| Place | Earlier figure | Corrected lower bound |
|---|---:|---:|
| §5.3, mean for k = 6 | 0.46376128 | 0.46376127 |
| §7.4, short target | 0.81901544 | 0.81901543 |
| §7.4, short increment | 0.30977818 | 0.30977817 |
| §7.4, long increment | 0.15525422 | 0.15525421 |

In §5.4 the average using the displayed truncated number equals 0.6950758 exactly. The preceding gain is strictly larger than 0.14015160. We have also restricted the statement of (2) to the odd exponents used by the argument and explicitly required all three absolute bases to exceed one in (16).

## How to audit the computations

The interval script uses the positive odd-power expansion of the logarithm on a reduced interval. It keeps the tail bound and uses rational endpoints with the correct signs. It bounds Euler’s constant from below using the trapezoid rule and bounds pi from below by Machin’s identity. It takes the local estimates as hypotheses.

In the signed square search, a bit records one distinct integer value. A bit is discarded only if a common prime factor is forced or a square residue is impossible. Surviving pairs are checked by exact gcd and integer square root. The factored branch allows bases equal to one. The larger search counts distinct values.

The trace sieve takes outward-rounded bounds for the last base. Its curve and twist remain fixed across auxiliary primes. Before any comparisons with the CSV, the program generates its own candidates and looks for a prime dividing each last base at which (24) fails. It then compares the entire list against the CSV. Reproducing that list checks a finite implication subject to the reduction in §8.

## 复核说明

公开稿已修正四个向上舍入的下界及一处等号。四个脚本复算了十组已知恒等式、部分严格常数、两组有限枚举和最终迹筛。脚本使用的局部估计及降层前提仍需数学审查。第九节与第十节保留研究记录中的结果，尚未配齐可独立重放的证书。完整分类暂作为候选论证。欢迎在反馈中指出具体节号、公式、遗漏的符号或输入及复现方法。
