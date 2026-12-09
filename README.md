# Triple Caterpillar Counterexamples to the Brosch–Puges Conjecture on Tree Profiles

For every integer $k\geq14$, a limit of rooted binary trees built from three caterpillars lies strictly above a point of the proposed double-caterpillar upper boundary of the joint $\mathrm{Cat}_k,E_6$ density profile. Moreover, the specific balanced double-caterpillar point fails to lie on the upper boundary for every such $k$.

## Source

Daniel Brosch and Diane Puges, *Getting to the root of the problem: sums of squares for limits of trees*, **Mathematical Programming** 218 (2026), 505–561. Published online 16 December 2025. Conjecture 1, Section 5.2, following Equations (12) and (13).

- [Published article and DOI](https://doi.org/10.1007/s10107-025-02305-1)
- [Preprint](https://arxiv.org/abs/2404.12838)

Conjecture 1 states that every point of the infinite double-caterpillar curve belongs to the upper boundary of the tree profile for all $k\ge4$. The authors establish the balanced points for $k=4,5,6$; the results here do not challenge those established cases.

## Construction

Write $(U,V)$ for joining two rooted binary trees under a new root. For each positive integer $m$, take

$$T_m=(\mathrm{Cat}_{106m},(\mathrm{Cat}_{47m},\mathrm{Cat}_{47m})).$$

The leaf proportions are $a=53/100$ and $b=47/200$ for each of the smaller caterpillars. The limiting densities are

$$X_k=a^k+2ka^{k-1}b+2(k+1)b^k+2k^2ab^{k-1},$$

$$Y=20a^3(2b)^3+20b^6=\frac{1000018048673}{3200000000000}>\frac5{16}.$$

Here $X_k$ is the induced leaf-subtree density of the $k$-leaf caterpillar, and $Y$ is the density of the six-leaf even tree, whose root splits into two three-leaf caterpillars.

For comparison, the double-caterpillar curve is

$$D_k(p)=p^k+(1-p)^k+k\bigl(p^{k-1}(1-p)+p(1-p)^{k-1}\bigr),$$

$$F(p)=20p^3(1-p)^3\le\frac5{16}.$$

| Limit construction | Caterpillar density, k = 14 | E6 density |
|---|---:|---:|
| Balanced double caterpillar | 0.001831054687500 | 0.312500000000000 |
| Triple caterpillar, 106:47:47 | 0.001852642908094 | 0.312505640210313 |

## Main results

1. For every integer $k\ge14$, the fixed triple construction has $X_k>(k+1)/2^{k-1}$ and $Y>5/16$. Continuity of the double-caterpillar curve provides a point with identical caterpillar density and strictly smaller even-tree density. Thus the conjecture fails for every such $k$.
2. For every integer $k\ge14$, a triple construction with proportions $(a,(1-a)/2,(1-a)/2)$ for some $a\in(1/2,53/100)$ has exactly the balanced double-caterpillar caterpillar density and strictly larger even-tree density. This refutes the balanced point itself, not just a nearby point.

See [PROOF.md](PROOF.md) for a complete analytical proof, including the density derivation, convergence argument and monotonicity bounds.

## Reproduce

Python 3.10+; no third-party packages required.

```sh
python verify.py
```

The script checks the key rational inequalities, independently counts induced patterns by a finite-tree recursion, and checks the limiting formulas with exact multinomial enumeration for representative values of k. The all-k statement is proved analytically, not by a finite numerical test. [results.txt](results.txt) records the actual output, and [construction.json](construction.json) specifies the tree sequence.

## Scope

No claim is made about the truth of the conjecture for $7\le k\le13$, the exact upper boundary, or publication priority. The proof applies to rooted binary leaf-induced tree profiles, not ordinary vertex-induced subgraphs.

## License

[MIT](LICENSE).
