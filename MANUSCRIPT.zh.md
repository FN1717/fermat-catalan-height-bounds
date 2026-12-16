# 费马–卡塔兰方程的显式高度界与十组幂值的分类方案

**[FN1717](https://github.com/FN1717) · 2026-12-15 · 研究预稿 v0.1**

[English overview](README.md) · [复算范围与勘误](REVIEW.md) · [程序输出](results.txt)

> **复核中。** 本文给出一条拟覆盖所有严格双曲指数的论证。第 4–7 节的谱高度比较、局部接触估计和第 9–11 节的部分算术输入仍需独立审查。附带程序只检验所列有限步骤。本文未经同行评审或全链形式化，不主张首证。研究、推导、成稿及复算由 OpenAI Codex 深度参与。

**摘要**　对含平方项的本原幂和，考虑同一有理值上方的全部代数点。通过同时估计局部接触和这些点的平均高度，尝试消除平方根中只出现一次的素因子造成的损失。本文提出两个显式截断，并给出截断以下的幂值枚举、降层迹筛与小指数归约。第 12 节单列 abc 所给出的有限性，它不参与前十一节的分类推导。

**相关工作**　Kika Zen-U Hotta 的[预印本定理 1.4](https://hexagonmath.org/pdf/2612.02415v1#page=2)已提出相同的十组分类。本文查阅过该文，不调用其最终分类作为引理。第 7 节的二十四次覆盖与其覆盖 P 等价。具体地，若 $`P(T)=-(T-1)(T-9)^3/(64T^3)`$，则 $`P(1/t)=1-F(t)`$。这里的 P 只指对照映射，与第 3 节的整数记号无关。本文沿用 OpenAI 的绝对谱高度和 Beal 预印本的框架，重点供读者检查两个截断、例外素位和有限计算。

**阅读约定**　下文“得出”“排除”均表示在所引用定理及本稿前序推导成立时的结论。第 3 节提供背景，可从第 2 节直接跳至第 4 节。除另有下标，$`\log`$ 均为自然对数。有限位赋值取 $`v_\ell(\ell)=1`$，高度与局部权重沿用第 4 节所列原文的规范化。原文中涉及棱柱提升的一阶系数以 $`\partial`$ 表示。

## 一、完整分类结论

设

```math
a+b=c,\qquad a=x^i,\quad b=y^j,\quad c=z^k,
```

其中底数为正整数，三项两两互素，

```math
i,j,k\ge2,\qquad
\frac1i+\frac1j+\frac1k<1.
```

按幂值分类，允许交换两个加数，同一个数的不同幂表示只计算一次。

要证明的是下列十组幂值已经穷尽所有可能。

| 编号 | 本原幂等式 |
|---|---|
| 1 | $`1+2^3=3^2`$ |
| 2 | $`2^5+7^2=3^4`$ |
| 3 | $`7^3+13^2=2^9`$ |
| 4 | $`2^7+17^3=71^2`$ |
| 5 | $`3^5+11^4=122^2`$ |
| 6 | $`33^8+1549034^2=15613^3`$ |
| 7 | $`1414^3+2213459^2=65^7`$ |
| 8 | $`9262^3+15312283^2=113^7`$ |
| 9 | $`17^7+76271^3=21063928^2`$ |
| 10 | $`43^8+96222^3=30042907^2`$ |

第一组可取 $`1=1^7`$。上述十式的整数等式、互素性、严格双曲条件和幂值去重均已实际复算。

最大幂值为

```math
902576261010649.
```

Ratcliffe–Grechuk 的 [arXiv:2412.11933v2，命题 1.3 和表 1.2](https://arxiv.org/pdf/2412.11933v2#page=4) 给出同样的十组，并报告搜索到 $`2^{100}`$。

这一搜索跳过了已有分类文献处理的指数，其中当时包含依赖 GRH 的结果。下文对新出现的有限范围采用独立整数计算，避免把这项搜索直接当作全部分类的证明。

## 二、两个待复核的高度界

无平方指数的情形，调用 OpenAI [Beal 定理 1.1](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L110-L151)。

两个平方指数与严格双曲条件不相容。

剩下的情况统一写为

```math
X+Y=Z,\qquad
X=x^2,\quad |Y|=y^p,\quad |Z|=z^q,
```

其中

```math
3\le p\le q,\qquad
\gcd(X,Y)=1.
```

这里 $`y,z`$ 指正的绝对底数，允许 $`Y,Z`$ 带符号。第 7–10 节在奇指数处将符号移回底数。记

```math
M=\max(X,|Y|,|Z|),\qquad H=\log M.
```

含底数 $`1`$ 的情形由 [Mihăilescu 的 Catalan 定理](https://doi.org/10.1515/crll.2004.048) 得到第一组。以下首先讨论三个底数均大于 $`1`$ 的情况。

拟证明的两个高度界为

```math
\boxed{p\ge5,\quad q\ge7
\quad\Longrightarrow\quad M<2^{99}.}
\tag{1}
```

以及

```math
\boxed{
p=3,\quad q\ge17,\quad q\text{ odd}
\quad\Longrightarrow\quad
\begin{cases}
M<2^{289},&q=17,\\
M<2^{247},&q\ge19.
\end{cases}}
\tag{2}
```

式（2）限于奇数 $`q`$，后面只需使用素数及 $`25`$ 的情形。

这两个界不包含任何底数的素因子个数、平方自由核或类数。特别地，式（1）已经包含过去尤其困难的

```math
(2,5,7),\qquad (2,5,9).
```

式（2）与固定降层曲线的迹筛结合后，所有素指数 $`q\ge17`$ 均可排除。

---

## 三、含平方自由因子的背景估计

定义

```math
P=\prod_{\substack{\ell\text{ 为奇素数}\\v_\ell(x)=1}}\ell.
```

下表作为方法比较，采用 OpenAI Beal 稿第 3–7 节的局部比较公式及这里补出的二重素因子修正。

| 情形 | 复算得到的更精确上界 | 取整后的界 |
|---|---|---|
| $`p=3,\ y^3\ge M/2`$ | $`M<2^{56.943}P^{14.920}`$ | $`M<2^{57}P^{15}`$ |
| $`p=3,\ y^3<M/2`$ | $`M<2^{38.891}P^{5.996}`$ | $`M<2^{39}P^6`$ |
| $`p\ge4`$ | $`M<2^{40.130}P^{10.436}`$ | $`M<2^{41}P^{11}`$ |

### 1. 第一、第三个估计

在 OpenAI 稿的十二次覆盖 $`X_{\rm cov}`$ 上，选择一个至少为 $`M/2`$ 的非平方测量项。

OpenAI Beal 稿的测量率分别为

```math
G=.10009,\qquad G=.10729.
```

当 $`\ell>3`$ 且平方项恰有重数二时，四次根参数的赋值为 $`1/2`$。驯分歧的一阶估计给出

```math
v_\ell(\partial s)\ge-\frac12.
```

零权重检验的损失因此至多为

```math
\frac14\log\ell.
```

在 $`3`$ 处二重平方项产生的损失至多为

```math
\frac7{18}=\frac5{36}+\frac14.
```

新增的 $`1/4`$ 可直接计入 $`\log P`$。

在 $`2`$ 处，若四次根参数为 $`t`$，则

```math
v_2(t)=\frac12,\qquad
v_2(\partial t)\ge-\frac32.
```

分式线性变换的导数中保留因子 $`2`$，再开三次根，得到图表坐标的一阶下界 $`-1`$，对应损失至多 $`1/6`$。

结合 [Beal 稿的实位界及比较公式](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2736-L2868)，得到

```math
\left(G-\frac1{12}\right)H
<
.368+.224+G\log2+\frac14\log P.
\tag{3}
```

代入两种 $`G`$ 即得表中第一、第三行。

### 2. 第二个估计

令

```math
A=Y,\quad B=Z,\quad C=-X,
```

于是 $`A=B+C`$，且 $`A`$ 为最小项。

对OpenAI Beal 稿的六次覆盖 $`D`$，使用

```math
F=\frac{4(.12199)+3(.29349)/2}{7}
=\frac{185639}{1400000},
```

```math
G_1=.05112.
```

因为 $`q\ge7`$，在 $`B`$ 上可使用上述提高后的统一测量率。

对于平方项 $`C`$ 的二重素因子，普通素数的损失为 $`2G_1\log\ell`$。在 $`3`$ 处增加 $`7/78`$ 的基本损失，在 $`2`$ 处由成对频率计算得到节省

```math
s=\frac5{26}-2G_1
=\frac{3659}{40625}.
```

所以

```math
\begin{aligned}
\left(F+G_1-\frac16\right)H
<&\ .313+
\left(\frac14+\frac7{78}\right)\log3\\
&-.256040-s\log2+F\log2
+2G_1\log P.
\end{aligned}
\tag{4}
```

这里

```math
F+G_1-\frac16
=\frac{71621}{4200000}>0.
```

得到第二行所列上界。

OpenAI Beal 稿相应局部计算可核对 [二进部分](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2180-L2305) 和 [三进部分](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2446-L2650)。

### 3. 为什么必须换构造

若 $`x`$ 为奇平方自由数，且 $`x^2`$ 与 $`M`$ 同阶，则

```math
P=x\asymp M^{1/2}.
```

即使最好的第二个估计也只能推出

```math
M\ll M^3.
```

因此，这三个估计本身无法完成一般分类。

第 5 节改换覆盖以消除这个变量。

---

## 四、统一采用的谱高度比较

这一节是式（1）、（2）的共同基础。

调用 OpenAI 的 [绝对谱高度定理 2.1](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L784-L868) 和 [定理 3.3](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L1580-L1637)。

取双层频率区间 $`[1,T)`$，令

```math
R=2(1-1/T).
```

局部图表中设目标直线为 $`\alpha`$，待测点写成

```math
[\alpha+s\beta],
```

并有

```math
v_\ell(s)\ge c,\qquad
v_\ell(\partial s)\ge d,\qquad d\le c.
```

目标高度为 $`S`$，权重为 $`w\log\ell`$。

由 [OpenAI 的一阶提升与双层检验](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1399-L1649)，可取局部贡献下界

```math
g_T(c,d,S,w)=
\frac{
\displaystyle\int_1^T
\min(wu,d,2c-wu)\frac{du}{u^2}
-Sw
}{R}.
\tag{5}
```

当 $`w>0`$，令

```math
a=\max(1,\min(T,d/w)),
```

```math
b=\max(1,\min(T,(2c-d)/w)).
```

直接积分得到

```math
g_T=
\frac{
w(\log(ab/T)-S)+d(1/a-1/b)
+2c(1/b-1/T)
}{R}.
\tag{6}
```

当 $`w=0`$，可取 $`\min(0,d)/2`$。

由于最小值函数的超可加性，同时增加 $`c,d,w`$ 时，可以把对应的增量下界相加。这使得后面的有限个端点验证能够覆盖无界的实际赋值。

### 全局费用

固定同一个代数点作为所有频率的标记，比较定理给出

```math
\sum_\ell\sum_{v\mid\ell}n_vg_v\log\ell
\le h(P_U)+\Phi(T,\eta).
\tag{7}
```

这里 $`\eta=+1`$ 总可使用。所有共轭标记均为实点时可以使用 $`\eta=-1`$。

设

```math
\Gamma=\gamma+\log(2\pi).
```

由谱高度稿中的实位积分与不同频率的标量接触项，计算出

```math
\begin{aligned}
\Phi(T,\eta)
={}&
\frac12\left(
\frac{T\log T-(T-1)\log(T-1)}{T-1}
-\Gamma\right)\\
&+\frac{\eta}{4(1-1/T)}
\left(
2\log2
-2(1+1/T)\log(1+1/T)
+\frac2T\log(2/T)
\right)\\
&+\frac{
\displaystyle\sum_{\ell^j<T}
\log\ell\,(\ell^{-j}-1/T)
}{1-1/T}.
\end{aligned}
\tag{8}
```

严格上界如下。

| $`T`$ | $`\eta`$ | $`\Phi`$ 上界 |
|---:|---:|---:|
| 4 | $`+1`$ | $`-.31891`$ |
| 3 | $`+1`$ | $`-.42606`$ |
| 3 | $`-1`$ | $`-.68768`$ |
| 2 | $`+1`$ | $`-.42944`$ |

对于 $`T\le4,\ell=2,3`$，零权重下还需要OpenAI Beal 稿的成对频率改进。若 $`v_\ell(\partial s)\ge-a`$，损失至多为

```math
\mathcal O_{T,\ell}(a)=
\frac a2-
\frac{\min\{a(\ell+1),2\}
(1/\ell-1/T)_+}{R}.
\tag{9}
```

这一步保留了同一输入的共同核条件。

### 一阶系数的精度

下面多次使用比单纯整性更精确的一条事实。

若 $`Q`$ 是 $`\mathbf Z_\ell`$ 上的多项式，各个代数参数 $`t_i`$ 都整，满足

```math
Q(\mathbf t)=0,
```

并且展开后每一个单项式的赋值均至少为 $`a`$，则

```math
v_\ell\left(
\sum_iQ_{X_i}(\mathbf t)\partial t_i
\right)
\ge\max(0,a-1).
\tag{10}
```

给出证明以便核查。

在 $`A_{\inf}`$ 内，记赋值为 $`s`$ 的 Teichmüller 元素为 $`u_s`$，定义

```math
J_a=\sum_{j=0}^{\lceil a\rceil}
\ell^ju_{\max(a-j,0)}A_{\inf}.
```

约定 $`a\le0`$ 时 $`J_a=A_{\inf}`$。

这个理想中的元素经 $`\theta`$ 求值，赋值至少为 $`a`$。模 $`\ell`$ 约化可得

```math
\ell B\in J_a\Longrightarrow B\in J_{a-1}.
```

写 $`\xi=\ell-\langle\ell\rangle`$。若 $`\xi B\in J_a`$，先模 $`\ell`$ 约化，得到 $`B`$ 的首个 Teichmüller 分量赋值至少 $`a-1`$。扣去这个分量后，对剩下的 $`\ell B'`$ 使用上一式并归纳，得到

```math
v_\ell(\theta B)\ge\max(0,a-1).
```

现在

```math
Q(\langle\mathbf t\rangle)=\xi B\in J_a.
```

将代数提升

```math
\widetilde t_i=\langle t_i\rangle+\xi\partial t_i
```

代入 $`Q`$，模 $`\xi^2`$ 展开，就得到（10）。

OpenAI Beal 稿所用的驯分歧估计

```math
v_\ell(\partial\log t)\ge-1
```

及非分歧整数的一阶整性仍照常使用。

---

## 五、平方项的覆盖与候选界  $`M<2^{99}`$

下面处理

```math
p\ge5,\qquad q\ge7.
```

实际上只需两项分别具有至少五重、七重的素因子赋值，因此可以允许不属于单一幂的整数项。

### 1. 两个覆盖

将原式带符号重排成 $`A=B+C`$，始终令 $`C=\pm x^2`$。

选择规则为

```math
\begin{cases}
|Y|\ge .45M:
&A=Z,\ B=Y,\ C=X,\ k=6,\\[2mm]
|Y|<.45M:
&A=Y,\ B=Z,\ C=-X,\ k=4.
\end{cases}
```

第二行自动满足

```math
|B|>.55M.
```

定义

```math
r^2=-B/C,\qquad
U^k=\frac{1+r}{1-r}.
\tag{11}
```

完整纤维分别有十二个和八个点。

取 $`\zeta^2+\zeta+1=0`$。

六边形坐标采用

```math
L_6(U)=(1-U,\zeta-\zeta^2U)
```

及 Gram 矩阵

```math
\frac2{\sqrt3}
\begin{pmatrix}
1&1/2\\1/2&1
\end{pmatrix}.
```

四边形坐标采用

```math
L_4(U)=(1-U,i(1+U))
```

及普通欧氏度量。

当 $`\omega^k=1`$，目标

```math
[L_k(\omega)]
```

全部是有理直线。短、长两类目标高度分别为

```math
(S_0,S_1)=
\begin{cases}
(\frac14\log(4/3),\frac14\log12),&k=6,\\
(0,\frac12\log2),&k=4.
\end{cases}
```

### 2. 整个纤维的高度

以 $`\mu^k=1-r`$ 同时清理分子、分母，使用 $`\mu L_k(U)`$ 作齐次代表。

设

```math
b=|B|/M,\qquad c=|C|/M.
```

记

```math
e_6(U)=
\begin{cases}
\min(v_3(1-U),1/2),&v_3(U)\ge0,\\
0,&\text{其他},
\end{cases}
```

```math
e_4(U)=
\begin{cases}
\min(v_2(1-U),1),&v_2(U)\ge0,\\
0,&\text{其他}.
\end{cases}
```

另有二进公共因子

```math
b_2=\min(v_2(1+r),v_2(1-r))-\min(0,v_2(r)).
```

按照行坐标的共同赋值逐项清理，得到

```math
\overline h
\le
\frac{H}{2k}+c_k+R_k
-\sum_{\ell=2,3}\overline{\delta_\ell}\log\ell,
\tag{12}
```

其中

```math
c_6=\frac14\log3,\qquad
c_4=\frac12\log2,
```

```math
\delta_\ell=e_k(U)+
\mathbf1_{\ell=2}\frac{b_2}{k},
```

这里 $`e_k`$ 只在对应的特殊素位取非零值。

实位剩余项满足

```math
R_k\le\frac12\log2.
```

证明只需分别处理 $`r`$ 为实数或纯虚数。当 $`r`$ 为实数时，用 $`z^{2/k}`$ 的凹性。当 $`r`$ 为纯虚数时，利用 $`b+c=1`$。

在 $`k=4`$、$`r`$ 为实数且 $`b<1`$ 的情形，有 $`c=1`$，进一步得到

```math
R_4=\frac14\log(2+2\sqrt{1-b})<.30162.
```

当 $`r`$ 为纯虚数时，每个共轭下都有 $`|U|=1`$，四边形坐标给出全实标记。因此可以采用 $`\Phi(3,-1)`$。

### 3. 普通素位

若 $`\ell>3`$ 整除 $`B`$，记 $`m=v_\ell(B)`$。

每个标记与某个目标有接触

```math
c=\frac m2,\qquad d=c-1.
```

两类目标各占一半。

在 $`k=6`$ 取 $`T=4`$，在 $`k=4`$ 取 $`T=3`$。

下面是用（6）直接积分的下界。

| $`k`$ | $`(c,d)`$ | 短、长权重 | 平均贡献下界 |
|---|---|---|---:|
| 6 | $`(2.5,1.5)`$ | $`1.105,.806`$ | .46376127 |
| 4 | $`(3.5,2.5)`$ | $`1.936,1.628`$ | .92366035 |
| 6 | 增量 $`(1,1)`$ | $`.48,.36`$ | .23251619 |
| 4 | 增量 $`(1,1)`$ | $`.57,.48`$ | .29707290 |

因此统一可取

```math
G_6=.09275,\qquad G_4=.13194,
```

使每个普通测量素位满足

```math
\overline g\ge mG_k.
```

若 $`\ell\mid C`$，则 $`m=v_\ell(C)`$ 为正偶数，$`1/r`$ 的赋值至少为一，所以一阶项整。

若 $`\ell\mid A`$，则 $`U`$ 或 $`1/U`$ 的赋值为 $`m/k\ge1`$。

这正是消除 $`P`$ 的原因。**平方项恰好二重的素因子，在新覆盖上不再产生高度损失。**

### 4. 二进位

当 $`B`$ 为偶数，写

```math
E=\frac{2r}{1-r},\qquad
h=v_2(E)=1+\frac m2,\qquad n=v_2(k).
```

由 $`r^2\in\mathbf Q_2`$ 得

```math
v_2(\partial\log E)\ge-2.
```

因为 $`h>2n`$，在 $`1`$ 附近开 $`k`$ 次根，得到

```math
U=\omega(1+t),\qquad
v_2(t)=h-n.
```

对

```math
(1+t)^k-1-E=0
```

使用（10），各单项式的赋值至少为 $`h`$，于是

```math
v_2(\partial t)\ge h-n-2.
```

再清理图表中目标的共同因子，得到

```math
\begin{array}{c|cc}
&c&d\\ \hline
k=6&m/2&c-2\\
k=4&m/2-2e(\omega)&c-2
\end{array}
```

其中 $`k=4`$ 的短、长目标分别有 $`e(\omega)=1,1/2`$。

对于 $`k=6,m=5,6`$，需要保留低频和倍频的共同输入。OpenAI Beal 稿双频引理的第一层组合下界是

```math
J_2(x;c,d)=\min\left\{
\frac x2+\frac c2,\,
\frac x2+d+\frac12,\,
\frac{3x}2+1,\,
d-\frac x2+\frac{c+1}2
\right\}.
```

- $`m=5`$ 时取零权重，得到 $`g\ge1/3`$。
- $`m=6`$ 时取 $`w=1/4`$。在 $`x=u/4\in[1/4,1/2]`$ 上，下两层与上第一层合计至少 $`1+3x/2`$，上第二层单独贡献至少 $`x`$，按倍频权重折算，总计至少 $`1+2x`$。
- $`m\ge7`$ 时用 $`m=7`$ 的权重 $`1.385,.806`$ 及普通增量，基点平均贡献大于 .48391857。

对于 $`k=4,m=7`$，短目标取零权重，长目标取 .35。计入高度约分后的平均贡献至少为

```math
\frac{-1/4+.14015160+1+1/2}{2}
=.6950758.
```

其余 $`m`$ 用增量覆盖。

如果偶数项是 $`C`$，因为 $`m=v_2(C)`$ 为偶数，

```math
v_2(\partial(1/r))\ge0.
```

六边形图表给出 $`d\ge-1`$。四边形情形还需保留

```math
v_2(1-U)=1/4.
```

从

```math
s(1-U)-i(1+U)=0
```

先应用多项式一阶公式再除以 $`1-U`$，得到 $`d\ge-3/2`$。利用（9）并减去高度约分 $`1/4`$，损失至多 $`1/4`$。

如果偶数项是 $`A`$，则 $`b_2=1`$，且

```math
v_2(U_0)=\frac{m-2}{k},
\qquad U_0\in\{U,1/U\}.
```

开根及图表换元分别给出 $`k=6`$ 时 $`d\ge-7/6`$，$`k=4`$ 时 $`d\ge-5/4`$。计入 $`b_2/k`$ 后也满足以下统一损失上界。

```math
\boxed{\lambda_2(6)\le\frac16,\qquad
\lambda_2(4)\le\frac14.}
\tag{13}
```

### 5. 三进位

$`k=4`$ 的情况在 $`3`$ 处仍属于驯分歧，行列式为单位，无额外损失。

当 $`k=6`$ 且 $`3\mid B`$，三次根在两个符号附近分支。令 $`j=0,1`$，则 [OpenAI Beal 稿的三进开立方引理](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2490-L2538) 给出

```math
c=\frac m2-\frac32+j,\qquad
d=c-1,\qquad
e=\frac{1-j}{2}.
```

在 $`m=5`$ 处，短目标取零权重，长目标取 .537，平均贡献至少为

```math
\frac{.5+.19152326}{2}
>5G_6-\frac5{36}.
```

当 $`3\mid A`$ 时，$`m\ge7`$，有

```math
v_3(\partial U_0)\ge m/6-2.
```

从图表行列式恢复半个单位，得 $`d\ge-1/2`$。

当 $`3\mid C`$，或三项均为三进单位时，同样得到 $`d\ge-1/2`$。

所以

```math
\boxed{\lambda_3(6)\le\frac5{36},\qquad
\lambda_3(4)\le0.}
\tag{14}
```

### 6. 有理标记问题

这里不能直接假定每个 $`P_U`$ 都非有理。

我们只须反证 $`M\ge2^{99}`$ 的情形。以上正权重可以选择成使每个标记上的总权重满足

```math
W\ge .1(\log|B|-7\log6)>R.
```

其原因是普通测量素位的权重至少为 $`.1m`$，特殊素位至少为 $`.1(m-7)_+`$。

标记本身不可能是所用目标，因为 $`B\ne0`$。因此即使该标记有理，也不会成为质量超出一半的直线。若发生另一条目标直线质量超限，则使用谱高度稿 [定理 3.3 中允许有理标记的直接比较公式](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/build/main.tex#L1580-L1637)。

由于所有目标高度均非负，仍得到（7）。

### 7. 闭合高度

结合（12）至（14），有

```math
\left(G_k-\frac1{2k}\right)H
\le
c_k+R_k+\Phi+
\lambda_2\log2+\lambda_3\log3-G_k\log b.
\tag{15}
```

实际有理区间复算结果为

| 情形 | $`\log_2M`$ 严格上界 |
|---|---:|
| $`k=6,\ b\ge.45`$ | 98.740 |
| $`k=4,\ b\ge.55,\ b<1,\ r`$ 实 | 98.598 |
| $`k=4,\ b=1,\ r`$ 实 | 91.546 |
| $`k=4,\ r`$ 纯虚 | 53.557 |

全部严格小于 $`99`$。

由此得到式（1）。

---

## 六、式（1）的完整有限排除

计算中构造两组幂值

```math
\mathcal A=\{u^n: u\ge2,\ n\ge5,\ u^n<2^{99}\},
```

```math
\mathcal B=\{v^n: v\ge2,\ n\ge7,\ v^n<2^{99}\}.
```

按整数值去重，得到

```math
|\mathcal A|=1031723,\qquad
|\mathcal B|=27621.
```

总计

```math
28497220983
```

个有序幂值对。

对每一对检验三种可能的平方值

```math
a+b,\qquad a-b,\qquad b-a.
```

采用位集实现以下穷举逻辑。

```python
from math import gcd, isqrt

for b in B:
    for sign1, sign2 in [(1, 1), (1, -1), (-1, 1)]:
        candidates = all_A
        for m in moduli:
            candidates &= allowed_mask[m, b % m, sign1, sign2]
        for a in candidates:
            w = sign1*a + sign2*b
            if 0 < w < 2**99:
                if gcd(a, b) == 1 and isqrt(w)**2 == w:
                    record(a, b, w)
```

每个掩码只排除不满足

```math
\gcd(a,b,m)=1,\qquad
\pm a\pm b\text{ 是模 }m\text{ 平方}
```

的项。

使用 $`64`$ 及从 $`3`$ 到 $`71`$ 的奇素数，计算结果如下。

| 平方候选 | 模筛剩余 | 范围内精确整数检查 | 命中 |
|---|---:|---:|---:|
| $`a+b`$ | 27841 | 26871 | 0 |
| $`a-b`$ | 26087 | 13421 | 0 |
| $`b-a`$ | 30761 | 10892 | 0 |

还进行了反向枚举，交换位集与循环集合，使用 $`16,27`$ 以及从 $`5`$ 到 $`83`$ 的素数。三项在范围内检查的数量分别为 $`2835,1474,1256`$，仍然全部为零。

结合式（1）和上述有限枚举，拟排除

```math
\boxed{p\ge5,\quad q\ge7,\quad \min(x,y,z)>1.}
\tag{16}
```

附带的 [powers.py](powers.py) 实现上述反向枚举。

---

## 七、平方、立方与大奇指数

现在处理

```math
X+Y=Z,\qquad
X=x^2,\quad Y=y^3,\quad Z=z^q,
```

允许 $`y,z`$ 为负整数，先取 $`q\ge17`$ 的奇指数。

### 1. 当 $`|Z|\ge M/2`$

使用（11）的 $`k=3`$ 版本，

```math
A=Y,\quad B=Z,\quad C=-X.
```

取六边形坐标，三个短目标，$`T=2`$，令

```math
w=.65c.
```

测量项的接触和一阶下界为

```math
\begin{array}{c|ccc}
&c&d&e\\ \hline
\ell>3&m/2&c-1&0\\
\ell=2&1+m/2&c-2&0\\
\ell=3&m/2-3/2&c-1&1/2
\end{array}
```

在 $`m=17`$ 处，三类贡献分别大于

```math
3.006147,\qquad 3.165941,\qquad 2.945248.
```

全部大于 $`17(.173)`$。

增量每单位接触的贡献大于 .362723，故所有更高重数也成立。

未测量项在普通素数处没有损失。二进损失由 $`b_2/3`$ 抵消，三进损失至多 $`1/4`$。

于是

```math
\left(.173-\frac16\right)H
<
\frac14\log3+\frac12\log2
-.42944+\frac14\log3+.173\log2.
```

得到

```math
\boxed{\log_2M<133.568.}
\tag{17}
```

### 2. 当 $`|Y|\ge M/2`$

采用二十四次覆盖。

取

```math
a=X/Z,\qquad b=Y/Z,\qquad a+b=1,
```

```math
F(t)=\frac{(27t^2-18t-1)^2}{64t},
\qquad t=U^6.
```

要求

```math
F(t)=a.
```

两个完全恒等式为

```math
F(t)-1=\frac{(t-1)(9t-1)^3}{64t},
```

```math
F'(t)=
\frac{(9t-1)^2(27t^2-18t-1)}{64t^2}.
```

因此该覆盖在三个幂值处的分歧结构是

| 幂值 | 完整纤维的分歧指数 |
|---|---|
| $`X`$ | 十二个二重分支 |
| $`Y`$ | 六个一重分支，六个三重分支 |
| $`Z`$ | 一个六重分支，一个十八重分支 |

这三种分歧分别利用了三个幂。

- $`X=x^2`$ 清掉十二个二重分支的普通分歧。
- $`Y=y^3`$ 清掉六个三重分支，并在另外六个一重分支产生完整测量。
- $`Z=z^q`$ 给出六重和十八重极点的高重数控制。

### 3. 平均高度与非有理性

令

```math
G(U)=Z(27U^{12}-18U^6-1)^2-64XU^6.
```

其系数绝对值之和至多

```math
2180M.
```

由多项式 Mahler 测度与非阿基米德系数范数，求二十四个根的平均高度，得到

```math
\overline h\le
\frac H{24}+\frac{\log2180}{24}
+\frac14\log3+\frac12\log2
-\overline e_3\log3.
\tag{18}
```

还必须排除有理标记。

若 $`P_U=[L_6(U)]`$ 有理，则

```math
U\in\mathbf Q(\sqrt{-3}),\qquad |U|=1.
```

从 $`F(t)`$ 有理得 $`F(t)=F(1/t)`$，而

```math
F(t)-F(1/t)
=
\frac{(t-1)(t+1)
(27t^2-46t+27)(27t^2+10t+27)}
{64t^3}.
```

两个二次因子的判别式分别为

```math
-800,\qquad -2816.
```

它们在 $`\mathbf Q(\sqrt{-3})`$ 中均无根。

$`t=1`$ 给出 $`Y=0`$。$`t=-1`$ 给出

```math
X/Z=-121/4.
```

由本原性可知分母必须为 $`4`$，与 $`Z=z^q,\ q\ge17`$ 矛盾。

因而所有标记均非有理。

### 4. 普通素数，产生正余量

取 $`T=4`$，仍用六边形坐标，令

```math
G_Y=.05004.
```

当 $`\ell>3`$ 且 $`m=v_\ell(Y)\ge3`$，六个一重分支产生

```math
c=m,\qquad d=m-1.
```

短、长目标各有三个。

当 $`m=3`$ 时，取权重 $`1.364,1.036`$，（6）给出的两类贡献分别大于

```math
.81901543,\qquad .38215262.
```

于是完整纤维的平均贡献满足

```math
\frac{.81901543+.38215262}{8}
>3G_Y.
```

增量也满足

```math
\frac{.30977817+.15525421}{8}>G_Y.
```

对于 $`\ell\mid X`$，平方的偶重数抵消二次分歧。对于 $`Y`$ 的另外六个三重分支，$`3\mid m`$，也无额外损失。

若 $`\ell\mid Z`$，六重分支在 $`m\ge17`$ 时无损失。十八重分支中存在的损失至多为

```math
\frac{18}{24}\frac{(1-m/18)_+}{2}
=\frac{(18-m)_+}{48}.
```

因此全部普通素数的损失不超过

```math
\frac{(18-q)_+}{48q}H.
\tag{19}
```

注意这里已经允许 $`q=17`$。不需要假设所有分支的重数都至少十八。

### 5. 二进位的完整计算

令

```math
V=U^3,\qquad
h=\frac{27V^4-18V^2-1}{8V}.
```

则

```math
h^2=a,\qquad
P_h(V)=27V^4-18V^2-8hV-1=0.
```

两个关键关系为

```math
VP_h'(V)=(9V^2-1)^2,
```

```math
(V-1)(3V+1)^3=8(h-1)V.
\tag{20}
```

**若 $`X`$ 为偶数。**

有 $`v_2(h)\ge1`$，且平方重数保证 $`v_2(\partial h)\ge0`$。

令 $`\delta=V-1`$，得到

```math
27\delta^4+108\delta^3+144\delta^2+
(72-8h)\delta+8(1-h)=0.
```

Newton 多边形给出

```math
v_2(\delta)=3/4,\qquad
v_2(P_h')=3.
```

各单项式的赋值至少为三，使用（10）得

```math
v_2(\partial\delta)\ge-1.
```

开三次根及换图表后，损失至多 $`1/6`$。

**若 $`Y`$ 为偶数。**

令 $`m=v_2(Y)`$。它是正的三的倍数。

同时改变 $`h,V`$ 的符号，可令

```math
v_2(h-1)=m-1.
```

写 $`s=3V+1=4+3\delta`$。由（20）

```math
v_2(\delta)+3v_2(s)=m+2.
```

完整赋值分支为

| $`m`$ | $`v_2(\delta)`$ | $`v_2(s)`$ |
|---|---:|---:|
| 3 | $`5/4`$ | $`5/4`$ |
| 6 | 2 | 2 |
| $`\ge9`$，一重分支 | $`m-4`$ | 2 |
| $`\ge9`$，三重分支 | 2 | $`m/3`$ |

在前两行和一重分支，按 $`\delta`$ 展开（20）。在其余分支，按 $`s`$ 展开。每个单项式赋值至少为 $`m+2`$。

又

```math
v_2(P_h')=2+2v_2(s).
```

所以（10）提供的相应一阶下界依次为

```math
-\frac12,\quad 1,\quad m-5,\quad m/3-1.
```

在 $`m=3,6`$ 可以不加权，损失分别至多 $`3G_Y,6G_Y`$。

在 $`m\ge9`$，一重分支可以取 $`c=m-4,\ d=c-1`$，其余分支一阶系数整。总损失至多 $`4G_Y`$。

**若 $`Z`$ 为偶数。**

记

```math
m=v_2(Z),\qquad \gamma=m/2-3,\qquad K=1/(8h).
```

有 $`v_2(K)=\gamma`$，且 $`v_2(\partial\log K)\ge-2`$。

小根和大根分别满足

```math
V=K(27V^4-18V^2-1),
```

```math
W^3=K(27-18W^2-W^4),\quad W=1/V.
```

对应赋值为 $`\gamma,\gamma/3`$，所占比例为 $`1:3`$。

由（10）及开三次根，得到图表一阶下界

```math
\gamma/3-2,\qquad \gamma/9-2.
```

代入（9）求平均，$`m=17`$ 时损失小于 .273，$`m\ge19`$ 时小于 .23。

综合三种情况，

```math
\boxed{\lambda_2\le .301.}
\tag{21}
```

### 6. 三进位的完整计算

**若 $`3\mid X`$。**

写 $`W=1/V`$。有

```math
W^4+8hW^3+18W^2-27=0.
```

$`h`$ 在非分歧扩张中，赋值至少为一。Newton 多边形给出

```math
v_3(W)=3/4,\qquad v_3(P'_W)=9/4.
```

由（10）

```math
v_3(\partial W)\ge-1/4.
```

开立方后得到

```math
v_3(\partial U_0)\ge-7/4.
```

六边形图表行列式恢复半个单位，因而 $`d\ge-5/4`$。根据（9），损失至多 $`37/72`$。

**若 $`3\mid Z`$。**

一支 $`t`$ 为小根，赋值为 $`m=v_3(Z)`$。其他三支令 $`1/t=9J`$，得

```math
J^3=\frac1{64a}(1-6J-3J^2)^2.
```

所以

```math
v_3(J)=m/3,\qquad
v_3(\partial J)\ge m/3-2.
```

开六次根、换图表后，最坏的 $`m=17`$ 给出 $`d\ge-11/9`$，仍满足损失上界 $`37/72`$。

**若 $`X,Z`$ 都是三进单位。**

每个 $`h`$ 对应一个单位根 $`V`$，以及三个满足 $`1/V=3K`$ 的根，其中 $`K`$ 为单位，满足

```math
3K^4+8hK^3+6K^2-1=0.
```

当 $`Y`$ 为三进单位时，

```math
h^2\equiv-1\pmod3,\qquad K\equiv-h\pmod3.
```

上式导数为

```math
12K(K^2+2hK+1),
```

赋值恰为一，故 $`v_3(\partial K)\ge-1`$。

当 $`3\mid Y`$ 时，同时调整符号，令 $`h`$ 接近 $`1`$。用

```math
(1-3K)(K+1)^3=8(h-1)K^3
```

得到

```math
v_3(K+1)=m/3,\qquad
v_3(\partial(K+1))\ge m/3-2\ge-1.
```

这两类大根均给出 $`d\ge-7/6`$，损失至多 $`17/36`$。

最后考察测量所用的六个单位根分支。若 $`m=v_3(Y)\ge3`$，由三进立方引理，

```math
c=m-\frac32+j,\quad
d=c-1,\quad e=\frac{1-j}{2}.
```

在 $`m=3`$，短、长权重取 .45 和 .806，贡献分别大于

```math
.22669866,\qquad .28728496.
```

因此计入高度约分后的平均贡献满足

```math
\frac{.22669866+.28728496+.5}{8}
>3G_Y-.024.
```

更高赋值由增量覆盖。

综合可得

```math
\boxed{\lambda_3\le\frac{37}{72}.}
\tag{22}
```

### 7. 全局高度闭合

把（18）、（19）、（21）、（22）代入全局比较，

```math
\begin{aligned}
\left(
.05004-\frac1{24}
-\frac{(18-q)_+}{48q}
\right)H
<&\frac14\log3+\frac12\log2
+\frac{\log2180}{24}\\
&-.31891+.301\log2\\
&+\frac{37}{72}\log3+.05004\log2.
\end{aligned}
\tag{23}
```

右边小于 $`1.430499`$。

有理区间复算给出

```math
\begin{array}{c|r}
q&\log_2 M\text{ 的严格上界}\\ \hline
17&288.727\\
\ge19&246.470
\end{array}
```

与（17）合并，即得式（2）。

[bounds.py](bounds.py) 对所列的关键严格数值比较给出有理数区间复算。对数可先提取二的幂，将变量约至 $`[1,2]`$，再用

```math
s=\frac{t-1}{t+1},
```

```math
0\le
\log t-2\sum_{j=0}^{19}\frac{s^{2j+1}}{2j+1}
\le\frac{2s^{41}}{41(1-s^2)}
```

进行上下界计算。附带程序多保留一项，并对含负号的对数选择相反方向的端点。

---

## 八、排除全部素指数 $`q\ge17`$

这一节把高度界真正转化成原方程排除。

对

```math
x^2+y^3=z^q
```

使用 Frey 曲线

```math
E_{x,y}:\quad v^2=u^3+3yu-2x,
```

其判别式为

```math
\Delta=-1728z^q.
```

由 Freitas、Naskręcki、Stoll 的 [引理 2.3 和命题 2.4](https://arxiv.org/pdf/1703.05058#page=5)，存在同一个椭圆曲线 $`F`$ 和同一个扭曲 $`d`$，满足

```math
E_{x,y}^{(d)}[q]\simeq F[q].
```

其中

```math
F\in
\{27a1,54a1,96a1,288a1,864a1,864b1,864c1\},
```

```math
d\in\{\pm1,\pm2,\pm3,\pm6\}.
```

通过改变 $`x`$ 的符号，可将 $`d`$ 限于 $`1,2,3,6`$。

关键是同一对 $`(F,d)`$ 必须在所有素数处同时成立。

### 1. 限制 $`z`$

由式（2），

```math
|z|<2^{17}\quad(q=17),
```

```math
|z|<2^{247/q}\quad(q\ge19).
```

由 [FNS 推论 3.2](https://arxiv.org/pdf/1703.05058#page=9)，$`6\nmid z`$。

若 $`z`$ 只有素因子 $`2,3`$，则它是这两者之一的幂。应用 Bennett–Siksek [第 2.1 节表 1](https://wrap.warwick.ac.uk/id/eprint/171531/1/WRAP-Differences-between-perfect-powers-prime-power-gaps-22.pdf#page=7)，在

```math
x^2\pm\ell^\alpha=(-y)^3
```

中，$`\ell=2`$ 的可能指数至多九，$`\ell=3`$ 的可能指数至多五。

故不可能有 $`q\ge17`$。

因此 $`z`$ 必有一个至少为五的素因子，进一步

```math
5^q<2^{247}
```

对于 $`q\ge19`$ 成立，所以只须检查素数 $`17\le q\le106`$。计算时额外包含了 $`107`$。

### 2. 迹筛的精确算法

若 $`\ell\ge5,\ \ell\ne q,\ \ell\nmid z`$，枚举所有模 $`\ell`$ 的 $`x,y`$，满足

```math
x^2+y^3\equiv z^q\pmod\ell.
```

计算

```math
t_\ell(x,y)=
-\sum_{u\in\mathbf F_\ell}
\left(\frac{u^3+3yu-2x}{\ell}\right).
```

必要条件为

```math
t_\ell(x,y)\equiv
\left(\frac d\ell\right)a_\ell(F)
\pmod q.
```

若 $`\ell\mid z,\ \ell\ne q,\ \ell\ge5`$，则 $`c_4=-144y`$ 是单位，Frey 曲线在该处为乘法约化。由 Tate 曲线上的剩余表示，必须有

```math
a_\ell(F)^2\equiv(\ell+1)^2\pmod q.
\tag{24}
```

计算中使用的七条曲线依次为以下 Weierstrass 系数。

```python
F = [
    (0, 0, 1,   0,  -7),
    (1,-1, 0,  12,   8),
    (0, 1, 0,  -2,   0),
    (0, 0, 0,   3,   0),
    (0, 0, 0,  -3,   6),
    (0, 0, 0, -24,  48),
    (0, 0, 0,  24, -16)
]
```

下面给出可复算的筛选核心。这里 `R(l)` 返回包含零值的勒让德符号表。

```python
from math import isqrt
from functools import cache

@cache
def primes(n):
    return [p for p in range(5, n+1)
            if all(p % a for a in range(2, isqrt(p)+1))]

@cache
def R(l):
    v = [-1]*l
    for x in range(l):
        v[x*x % l] += 1
    return v

@cache
def trace(f, l):
    a,b,c,d,e = F[f]
    return -sum(R(l)[((a*x+c)**2 +
                 4*(x**3+b*x*x+d*x+e)) % l]
                for x in range(l))

@cache
def alltrace(l):
    T = [set() for _ in range(l)]
    seen = set()
    for a in range(l):
        for b in range(l):
            if (a,b) in seen:
                continue
            D = (a*a+b**3) % l
            if not D:
                continue
            t = -sum(R(l)[(u**3+3*b*u-2*a) % l]
                     for u in range(l))
            for d in range(1,l):
                seen.add((d**3*a % l, d*d*b % l))
                T[d**6*D % l].add(R(l)[d]*t)
    assert len(seen) == l*(l-1)
    return T

for q in primes(107):
    if q < 17:
        continue
    B = 289 if q == 17 else 247
    N = 2**((B+q-1)//q)
    for f in range(7):
        for d in (1,2,3,6):
            candidates = [
                z for z in range(-N,N+1)
                if abs(z) > 1 and pow(6,64,abs(z)) != 0
            ]
            for l in primes(199):
                if l == q:
                    continue
                t = R(l)[d % l]*trace(f,l)
                ok = [(t*t-(l+1)**2) % q == 0]
                ok += [
                    any((v-t) % q == 0
                        for v in alltrace(l)[pow(s,q,l)])
                    for s in range(1,l)
                ]
                candidates = [
                    z for z in candidates if ok[z % l]
                ]
                if not candidates:
                    break

            for z in candidates:
                assert any(
                    z % l == 0 and l != q
                    and (trace(f,l)**2-(l+1)**2) % q
                    for l in primes(abs(z))
                )
```

可执行版见 [trace_sieve.py](trace_sieve.py)，它核对 [survivors.csv](survivors.csv) 中每个剩余三元组及其排除素数。这里 `alltrace` 利用

```math
(a,b)\mapsto(d^3a,d^2b)
```

对应的二次扭曲轨道加速，且断言验证所有非奇异参数均已覆盖。

### 3. 计算结果

在使用所有不超过 $`199`$ 的指定辅助素数之后，

| 指数 | 剩余 $`(z,F,d)`$ 数量 |
|---|---:|
| 17 | 14 |
| 19 | 1 |
| 23 至 107 的全部素数 | 0 |

最后十五项全部可以用自身的实际素因子通过（24）排除。

| $`q`$ | $`z`$ | $`F`$ | $`d`$ | 排除素数 $`\ell`$ | $`a_\ell(F)`$ |
|---:|---:|---|---:|---:|---:|
| 17 | −18567 | 96a1 | 1 | 2063 | −48 |
| 17 | 3673 | 96a1 | 1 | 3673 | −38 |
| 17 | 16364 | 96a1 | 1 | 4091 | −4 |
| 17 | 44938 | 96a1 | 1 | 22469 | 90 |
| 17 | 97613 | 96a1 | 1 | 97613 | 282 |
| 17 | −49443 | 96a1 | 3 | 16481 | 234 |
| 17 | 95751 | 96a1 | 3 | 10639 | 92 |
| 17 | 101862 | 96a1 | 3 | 5659 | 60 |
| 17 | 127747 | 96a1 | 3 | 127747 | 124 |
| 17 | −111261 | 96a1 | 6 | 37087 | 332 |
| 17 | 32114 | 96a1 | 6 | 16057 | −86 |
| 17 | 101274 | 96a1 | 6 | 16879 | 20 |
| 17 | 108904 | 96a1 | 6 | 13613 | −126 |
| 17 | 108287 | 864c1 | 1 | 108287 | −528 |
| 19 | −1614 | 96a1 | 3 | 269 | 18 |

每一行都满足

```math
\ell\mid z,\qquad \ell\ne q,\qquad
q\nmid a_\ell(F)^2-(\ell+1)^2.
```

于是得到

```math
\boxed{
x^2+y^3=z^q,\quad q\ge17\text{ 为素数}
}
```

没有三个底数绝对值均大于一的本原解。

这一步已经完全消除大素指数，无须再做任何随底数增长的搜索。

---

## 九、指数 $`25`$ 的有限归约

> 本节使用外部参数化。仓库仅复算由式（25）及高度界推出的参数截断，尚未附完整的 Bernstein 证书及参数表。

这里可以绕开 Jaswal 关于指数 $`25`$ 的长篇下降证明。

由（23）

```math
M<2^{247}.
```

应用 Edwards 参数化，具体采用 Freitas–Stoll [定理 2.1 和表 3](https://arxiv.org/pdf/2506.10667#page=3)。

存在互素整数 $`u,v`$ 及 $`1\le i\le27`$，满足

```math
x=\pm f_i(u,v),\qquad
y=g_i(u,v),\qquad
-z^5=h_i(u,v),
```

其中 $`f_i,g_i,h_i`$ 次数分别为 $`30,20,12`$。

表 3 给出的 $`h_i`$ 按二项式归一化，另外两个多项式由

```math
g_i=\frac{\operatorname{Hess}(h_i)}{132^2},
```

```math
f_i=\frac{\operatorname{Jac}(h_i,g_i)}{240}
```

生成。

原计算记录报告重建了全部二十七组整数系数，并逐项检验

```math
f_i^2+g_i^3+h_i^5=0.
```

令

```math
N=\max(|u|,|v|).
```

对每组多项式的两个图表 $`(1,t),(t,1)`$，在 $`[-1,1]`$ 上精确验证

```math
4(g_i^2+h_i^2)>1.
\tag{25}
```

验证采用整数 Bernstein 细分。对于区间 $`[a,b]`$，把待证多项式 $`P`$ 变成

```math
(1+T)^{40}P\left(\frac{a+bT}{1+T}\right).
```

所有系数严格为正时得到该区间证书，否则二等分继续。

全部五十四个图表合计产生 636 个终止区间，最大细分深度为十一。另用精确 Sturm 序列复核，结果一致。

由齐次性，

```math
1<
4\left(
\frac{|y|^2}{N^{40}}
+
\frac{|z|^{10}}{N^{24}}
\right)
<
4\left(
\frac{2^{494/3}}{N^{40}}
+
\frac{2^{494/5}}{N^{24}}
\right).
```

但 $`N\ge20`$ 时右边严格小于一。

因此

```math
\boxed{N\le19.}
```

随后的完全整数枚举结果如下。

| 检查项 | 数量 |
|---|---:|
| 二十七组形式的本原参数对 | 12960 |
| 满足 $`h_i`$ 为带符号五次幂且在高度范围内的初筛项 | 10 |
| 进一步满足高度、互素条件 | 5 |
| 三个幂值均非零，按符号合并 | 1 |

唯一一项为

```math
(i,u,v,|x|,y,z)=(5,0,1,3,-2,1).
```

即

```math
3^2+(-2)^3=1^{25}.
```

所以指数 $`25`$ 只产生第一组已有解。

---

## 十、指数 $`13`$ 的外部依赖与复算记录

> 本节的类群关系和 Selmer 维数取自实验记录。仓库不含全部关系矩阵及局部下降证书，结论依赖下列外部结果。

这是整条证明中最需要明确交代的分支。

Jaswal 在 [《New exponents for the generalized Fermat equation $`x^2+y^3=z^n`$》定理 A、D](https://manvirjaswal.github.io/papers/x2-y3-zn/jaswal-generalized-fermat-2-3-n.pdf#page=2) 中给出。

- 指数 $`11`$ 的完整分类，无须 GRH。
- 指数 $`13`$ 的完整分类，条件是四个指定的五十六次数域的类数均不被三整除。

### 1. 精确核对所需的假设

令

```math
\Psi(v)=(v^2+3v+9)
(v^4+3v^3+5v^2-4v-4)^3.
```

对四个参数

```math
j\in\left\{
\frac{21952}{9},-216,-13824,1536
\right\},
```

定义

```math
K_j=\mathbf Q[v]/(\Psi(v)-j(v-1)),
```

```math
d=(v+2)^2+4,\qquad
L_j=K_j(\omega,\sqrt{d(3\omega-1)}),
```

其中 $`\omega`$ 是三次本原单位根。

需要证明

```math
\operatorname{Cl}(L_j)[3]=0
```

对四个域同时成立。

Jaswal 的[命题 16.5](https://manvirjaswal.github.io/papers/x2-y3-zn/jaswal-generalized-fermat-2-3-n.pdf#page=102) 使用 Belabas–Diaz y Diaz–Friedman 的 [推论 2.2](https://www.math.u-bordeaux.fr/~kbelabas/research/OnBach.pdf#page=6)。

该推论需要数域上类群特征对应的 Hecke $`L`$ 函数的临界带零点结论。

OpenAI 在十二月十一日公开的 [Dedekind ζ 函数扩展黎曼假设稿，定理 1.1 与推论](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L96-L108) 明确覆盖所有数域上的有限阶 Hecke 特征。[官方 Lean 范围说明](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/384.md) 也列出了这个结论。

所以，若接受该公开定理，Jaswal 在这里需要的 GRH 输入已经得到覆盖。

### 2. 四个域的类群计算

研究记录报告先构造四个域的乘法表，再计算极大整环与判别式并分解所需的素理想。所有域的次数均为 $`56`$，签名为 $`(0,28)`$。

复算结果如下。

| 曲线 | 判别式 | 生成界 $`T`$ | 素理想数 | 主理想关系模 $`3`$ 的秩 |
|---|---|---:|---:|---:|
| 96a1 | $`2^{84}3^{52}13^{54}`$ | 3433 | 517 | 517 |
| 864a1 | $`2^{84}3^{60}13^{54}`$ | 4931 | 685 | 685 |
| 864b1 | $`2^{84}3^{60}13^{54}`$ | 4888 | 613 | 613 |
| 864c1 | $`2^{84}3^{60}13^{54}`$ | 5171 | 665 | 665 |

生成界使用的精确不等式为

```math
\begin{aligned}
2\sum_{N\mathfrak p^m<T}
\frac{\log N\mathfrak p}{(N\mathfrak p)^{m/2}}
\left(1-\frac{m\log N\mathfrak p}{\log T}\right)
>
\log|D_L|\\
-56\left(\gamma+\log(8\pi)
-\frac{\pi^2}{2\log T}\right).
\end{aligned}
\tag{26}
```

用区间运算得到四个严格正余量，依次约为

```math
.000316075,\quad
.003265923,\quad
.001342247,\quad
.004243436.
```

随后独立搜索了总计 2480 条主理想关系，并以另一套整基和 Hermite 标准形重新验证。

具体核验每一条关系时，要求

```math
\alpha\in\prod_{\mathfrak p}\mathfrak p^{e_\mathfrak p},
```

以及精确范数等式

```math
|N_{L/\mathbf Q}(\alpha)|
=\prod_{\mathfrak p}
(N\mathfrak p)^{e_\mathfrak p}.
```

这两项合在一起给出主理想的准确分解。

设 $`R`$ 为这些关系生成的整数格。由表中的满秩结果，

```math
R+3\mathbf Z^s=\mathbf Z^s.
```

结合（26）保证的素理想生成性，

```math
\operatorname{Cl}(L)/3\operatorname{Cl}(L)=0.
```

由于类群有限，推出

```math
\boxed{\operatorname{Cl}(L)[3]=0.}
```

这项计算只需确认三主部分消失，不必确定整个类群的同构类型。

### 3. Selmer 群与最后的局部下降

下面列出对 Jaswal 第 16、17 节的复算记录。

重新构造 $`S`$ 外赋值为三的倍数的 Kummer 类，对合正负空间和局部三次幂商，并验证局部条件交集的维数。

| 曲线 | $`S`$ 中素理想数 | 负特征空间维数 | Selmer 维数 | 三进限制秩 |
|---|---:|---:|---:|---:|
| 96a1 | 15 | 18 | 4 | 4 |
| 864a1 | 17 | 20 | 2 | 2 |
| 864b1 | 19 | 20 | 4 | 4 |
| 864c1 | 19 | 20 | 2 | 2 |

这些结果与其表 14 一致。

对其补充材料列出的四十四个三进局部集合，重新计算中心的 Kummer 类后，四组分别剩下

```math
3,\quad1,\quad3,\quad0
```

个分支。

在剩余分支的有限方向检查中，复算了

```math
72+1512+1512=3096
```

项线性空间排除，均与作者结果一致。相关外部材料见 [Jaswal 论文及补充表](https://doi.org/10.5281/zenodo.23088578) 和 [计算资料](https://doi.org/10.5281/zenodo.23088537)。

**这部分的复核边界**是作者的解析覆盖论证及部分局部对数展开仍作为外部证明使用。有限方向计算的一致性无法单独验证整个 Chabauty 论证。

调用其定理 D，得到

```math
x^2+y^3=z^{13},\qquad xyz\ne0
```

只有

```math
(x,y,z)=(\pm3,-2,1).
```

所以指数十三也没有新的幂值解。

---

## 十一、全部剩余指数的收尾

### 1. $`p=3`$ 的合数指数

对于任意 $`q\ge7`$，它必然有下列类型之一的因子。

```math
6,7,8,9,10,15,25,
\quad\text{或素数 }\ell\ge11.
\tag{27}
```

证明很直接。如果没有至少十一的素因子，也不被七整除，则

```math
q=2^\alpha3^\beta5^\gamma.
```

避免八、九、二十五整除，要求 $`\alpha\le2,\beta,\gamma\le1`$。再避免六、十、十五，就只剩 $`1,2,3,4,5`$，与 $`q\ge7`$ 矛盾。

若 $`d\mid q`$，则可以把右侧写成

```math
z^q=(z^{q/d})^d.
```

因此只需核对（27）中的各项，偶数指数还须核对另一种带符号排列。

| 指数 | 分类依据 | 非单位新增解数 |
|---|---|---:|
| 6 | [Bennett–Chen–Dahmen–Yazdani，命题 6](https://personal.math.ubc.ca/~bennett/BeChDaYa-IJNT-2015.pdf#page=5) | 0 |
| 7 | [Poonen–Schaefer–Stoll，定理 1.1](https://arxiv.org/pdf/math/0508174#page=2) | 4 |
| 8 | [Bruin 1999，定理 1](https://doi.org/10.1023/A:1001529706709)及 [Bruin 2003，定理 1.3](https://www.cecm.sfu.ca/~nbruin/bruin_crelle.pdf#page=2) | 2 |
| 9 | [Bruin，定理 1.1](https://arxiv.org/pdf/math/0311002#page=2) | 1 |
| 10 | [Brown](https://arxiv.org/pdf/0911.2932#page=1)及 [Dahmen，定理 1](https://www.few.vu.nl/~sdn249/Modular2_2n_3.pdf#page=2) | 0 |
| 11 | [Jaswal，定理 A](https://manvirjaswal.github.io/papers/x2-y3-zn/jaswal-generalized-fermat-2-3-n.pdf#page=2) | 0 |
| 13 | 上节核查的定理 D | 0 |
| 15 | [Siksek–Stoll](https://arxiv.org/pdf/1309.4421#page=1) | 0 |
| 25 | 本文第九节 | 0 |
| 素数 $`\ge17`$ | 本文第七、八节 | 0 |

特别注意指数八的两个符号方向分别产生

```math
33^8+1549034^2=15613^3
```

和

```math
43^8+96222^3=30042907^2.
```

这两组必须同时保留。

指数因子约化不会创造新的幂值，所以 $`p=3`$ 的全部指数均已覆盖。

### 2. $`p=4,\ q\ge5`$

当

```math
x^2+y^4=z^q,
```

由 [Bennett–Ellenberg–Ng，定理 1](https://www.cs.uleth.ca/~nathanng/RESEARCH/BeElNgdraftFINAL.pdf#page=1) 排除。

对于差值情形

```math
x^2-y^4=\pm z^q,
```

若 $`4\mid q`$，使用四次幂的经典下降。若 $`6\mid q`$，使用 Bruin 1999 的定理。

指数五由 [Bruin 2003 的定理 1.1、1.2](https://www.cecm.sfu.ca/~nbruin/bruin_crelle.pdf#page=2) 给出两组

```math
2^5+7^2=3^4,
```

```math
3^5+11^4=122^2.
```

剩下可约至奇数 $`n\ge7`$。

分解

```math
(y^2+x)(y^2-x)=\pm z^n.
```

若 $`z`$ 为奇数，两个因子互素，各自为带符号 $`n`$ 次幂，得到

```math
u^n+v^n=2y^2.
```

由 [Bennett–Skinner 定理 1.1](https://doi.org/10.4153/CJM-2004-002-2) 排除，两个幂相等的退化情形对应 $`x=0`$。

若 $`z`$ 为偶数，则 $`x,y`$ 均为奇数，两个因子除以二后互素，其中恰有一个为偶数。因此

```math
y^2=\pm u^n\pm 2^{n-2}v^n,
```

且 $`u`$ 为奇数，$`\gcd(u,v)=1`$。

因为 $`n\ge7`$，

```math
u^n\text{ 至少七重},\qquad
2^{n-2}v^n\text{ 至少五重}.
```

这里需要第五节更一般的重数版高度界，尤其要允许其中一项为单位。若该推广成立，则

```math
\max(y^2,|u|^n,2^{n-2}|v|^n)<2^{99}.
```

于是 $`n\le100`$。实际枚举所有奇数 $`7\le n\le99`$，包括 $`|u|=1`$、$`|v|=1`$，并检查和及两个正差，命中为零。

### 3. $`p\ge5,\ q<7`$

只剩下

```math
(2,5,5),\quad(2,5,6),\quad(2,6,6).
```

重复指数 $`(2,5,5),(2,6,6)`$ 的两个符号方向，由 [OpenAI Beal 稿第九节重复指数推论](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L3663-L3688) 排除。

$`(2,5,6)`$ 中，

```math
x^2+y^6=z^5
```

由 [Bennett–Chen 定理 1](https://msp.org/ant/2012/6-4/ant-v6-n4-p.pdf#page=101) 排除。

另一方向

```math
x^2\pm z^5=y^6
```

由 [Bennett 等人的定理 1](https://personal.math.ubc.ca/~bennett/BeChDaYa-IJNT-2015.pdf#page=3) 排除。

在前述依赖和各分支论证成立的条件下，指数划分至此结束。

最终计数为

```math
\boxed{1+4+2+1+2=10.}
```

---

## 十二、有限性与完整分类分别成立到什么程度

若只要求费马–卡塔兰有限性，还可以单独调用 OpenAI 的 [abc 预印本](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-abc-conjecture-December-11-2026/paper.pdf)。

严格双曲条件保证

```math
\frac1i+\frac1j+\frac1k\le\frac{41}{42}.
```

因此

```math
\operatorname{rad}(abc)\le M^{41/42}.
```

在 abc 不等式中取 $`\varepsilon=1/42`$，得到

```math
M\ll M^{1763/1764}.
```

所以幂值三元组有限。

这个推导不能直接得到恰好十组。完整分类依靠前文的显式高度界、固定降层迹筛、指定指数分类及精确整数枚举。
