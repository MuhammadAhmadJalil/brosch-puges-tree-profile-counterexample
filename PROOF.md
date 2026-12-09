# Analytical proof

## 1. Definitions and statement

Use the rooted binary tree and leaf-induced density conventions of Brosch and Puges [1]. The size of a tree is its number of leaves. A sample of r distinct leaves determines an induced rooted binary tree after suppressing vertices with only one retained child (and moving the root down when necessary). The density of a pattern is the probability that a uniform r-element subset induces that pattern.

Let $C_r=\mathrm{Cat}_r$ be the rooted binary caterpillar with r leaves. It is obtained recursively by joining a single leaf to $C_{r-1}$, starting with the one-leaf tree. Every nonempty leaf subset of a caterpillar induces a caterpillar. Write $(U,V)$ for the rooted join, and let $E_6=(C_3,C_3)$ be the six-leaf even tree. There is only one rooted binary tree on three leaves, up to isomorphism.

The conjecture asserts that, for every integer $k\ge4$, every point of the double-caterpillar limit curve belongs to the upper boundary of the profile of $(C_k,E_6)$. Equations (12)–(13) in [1] give that curve as

$$D_k(p)=p^k+(1-p)^k+k[p^{k-1}(1-p)+p(1-p)^{k-1}],\qquad F(p)=20p^3(1-p)^3.$$

In particular, $D_k(1/2)=B_k=(k+1)/2^{k-1}$, $D_k(1)=1$, and $F(p)\le5/16$ because $p(1-p)\le1/4$. We will produce points of the profile with the same first coordinate and a strictly greater second coordinate than selected points of this curve.

## 2. Triple-caterpillar limits and density formulas

For real $a\in[1/2,53/100]$, set $b=(1-a)/2$. Take a sequence of joins $(C_{A_N},(C_{B_N},C_{C_N}))$ with $A_N+B_N+C_N=N$, all positive for large N, and proportions tending to $(a,b,b)$. For instance, choose $A_N=\lfloor aN\rfloor$, $B_N=\lfloor bN\rfloor$, and $C_N=N-A_N-B_N$. For $a=53/100$ we may use exactly $(A,B,C)=(106m,47m,47m)$.

For a fixed r and counts $(i,j,l)$ summing to r, the probability of sampling those numbers from the three caterpillars is

$$\frac{\binom{A_N}{i}\binom{B_N}{j}\binom{C_N}{l}}{\binom{N}{r}}\longrightarrow \frac{r!}{i!j!l!}a^ib^jb^l.$$

Each count triple determines the induced shape: a nonzero count t in one block gives $C_t$, and a join is suppressed when one side has no retained leaves. Thus every fixed pattern density converges, not only the two of interest. This produces a tree-limit point in the sense of [1] for every a in the interval, including irrational a.

For $k\ge14$, the caterpillar event can be decomposed according to the root split:

- All k samples lie in the large caterpillar: probability $a^k$.
- Exactly k−1 lie in the large caterpillar and one in the smaller pair: $2ka^{k-1}b$.
- All k lie in the smaller pair, and their induced tree is a caterpillar: $2b^k+2kb^k=2(k+1)b^k$ (splits 0:k, k:0, 1:k−1, k−1:1).
- Exactly one lies in the large caterpillar, and k−1 in the smaller pair form a caterpillar: $ka[2b^{k-1}+2(k-1)b^{k-1}]=2k^2ab^{k-1}$.

These are disjoint and exhaustive, because the root of $C_k$ has a single-leaf child. Hence

$$X_k(a)=a^k+2ka^{k-1}b+2(k+1)b^k+2k^2ab^{k-1}.$$

For $E_6$, the root split must be 3:3. This occurs either at the outer join (three leaves in the large block and three in the smaller pair) or at the inner join (three in each small block and none in the large block). A sample entirely in a single caterpillar cannot induce $E_6$. Every three-leaf induced tree is $C_3$, so no extra condition is needed. Consequently

$$Y(a)=20a^3(2b)^3+20b^6=20\left[a^3(1-a)^3+\frac{(1-a)^6}{64}\right].$$

## 3. A fixed counterexample for every k ≥ 14

Put $a_*=53/100$, $b_*=47/200$. Direct rational calculation gives

$$Y(a_*)-\frac5{16}=\frac{18048673}{3200000000000}>0.$$

All terms in $X_k$ are positive. Discarding the last two terms gives

$$\frac{X_k(a_*)}{B_k}>(2a_*)^{k-1}\frac{a_*+k(1-a_*)}{k+1}>(1-a_*)(2a_*)^{k-1}.$$

The second strict inequality uses $a_*>1-a_*$. Since $2a_*=53/50>1$, for $k\ge14$ the last expression is at least

$$\frac{47}{100}\left(\frac{53}{50}\right)^{13}>1.$$

The final inequality is exactly the integer inequality $47\cdot53^{13}>100\cdot50^{13}$, which is also checked in the verifier. Thus $B_k<X_k(a_*)\le1$, the upper bound following from its interpretation as a probability.

Since $D_k$ is continuous on $[1/2,1]$ and takes the values $B_k$ and 1 at the endpoints, there is some $p_k$ in that interval with $D_k(p_k)=X_k(a_*)$. But

$$Y(a_*)>5/16\ge F(p_k).$$

These two limit points have identical first coordinates, and the triple point has strictly larger second coordinate. Therefore the double point cannot lie on the upper boundary. This disproves Conjecture 1 for every integer $k\ge14$. No monotonicity of $D_k$ or assumption about the shape of the profile is needed.

## 4. Failure of the balanced point itself

We now hold the first coordinate fixed at $B_k$.

At $a=1/2$, $b=1/4$, substitution gives

$$\frac{X_k(1/2)}{B_k}=\frac12+\frac{k+1+2k^2}{(k+1)2^k}<\frac12+\frac{1+2k}{2^k}<1\qquad(k\ge14).$$

For the last inequality, $(1+2k)/2^k$ decreases for all integers $k\ge1$, since $2k+3<2(2k+1)$ for $k\ge1$. At k=14 it is $29/16384<1/2$. Section 3 gives $X_k(a_*)>B_k$. Since $X_k(a)$ is a polynomial in a (after substituting $b=(1-a)/2$), continuity gives an $a_k\in(1/2,a_*)$ with $X_k(a_k)=B_k$.

It remains to show that this unknown parameter still gives a greater even-tree density. Put $t=a/(1-a)$, so $t\ge1$ and t increases strictly with a. Then

$$Y(a)=20\frac{t^3+1/64}{(1+t)^6},$$

and the derivative with respect to t is

$$20\frac{3t^2(1-t)-6/64}{(1+t)^7}<0\qquad(t\ge1).$$

Therefore $Y(a)$ decreases strictly on $[1/2,a_*]$. In particular,

$$Y(a_k)>Y(a_*)>5/16=F(1/2).$$

The triple limit with parameter $a_k$ has the same caterpillar density as the balanced double caterpillar but strictly larger even-tree density. This proves that the balanced point is not on the upper boundary for any integer $k\ge14$. QED.

## 5. Computational cross-check and scope

The companion verifier checks the exact rational inequalities used at k=14, compares the limiting formulas to a separate multinomial enumeration of induced shapes, and computes finite-tree counts recursively using binomial coefficients. These checks supplement the analytical proof; finite tests alone cannot establish the all-k statement.

The proof does not claim that the fixed 106:47:47 limit itself has exactly the balanced first coordinate; it has a strictly larger one. The balanced-point result uses the continuously varying triple family. It also does not determine the true upper boundary, or make a claim for k=7 through 13. Publication priority is not asserted.

## Reference

[1] D. Brosch and D. Puges, *Getting to the root of the problem: sums of squares for limits of trees*, Mathematical Programming 218 (2026), 505–561, Section 5.2, Conjecture 1. [DOI: 10.1007/s10107-025-02305-1](https://doi.org/10.1007/s10107-025-02305-1). Online 16 December 2025. [arXiv:2404.12838](https://arxiv.org/abs/2404.12838).
