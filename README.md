# How often do prime representations occur?

Two predictions of Zhi-Wei Sun concern how many representations an integer has as a prime plus two terms from familiar sequences. Both can be tested by averaging along a carefully chosen arithmetic progression.

| Representation counted | Prediction for the lower limit of the count divided by $\log n$ | Result |
| --- | --- | --- |
| Odd prime + Fibonacci + Fibonacci, with at least one odd Fibonacci number | Between 2 and 3 | At most 1.763170 |
| Odd prime + Lucas + Catalan | Positive | Exactly 0 |

The first prediction dates to December 2008. The second was recorded in January 2009. Each associated existence question remains open. The US$250 counterexample offer for two Fibonacci numbers requires a specific integer admitting no representation even under Sun’s weaker original conditions. [A154257](https://oeis.org/A154257) · [A154940](https://oeis.org/A154940) · [Sun’s prize announcement](https://listserv.nodak.edu/cgi-bin/wa.exe?A2=NMBRTHRY;65ce2465.0901)

## Two Fibonacci numbers

Write $F_0=0$, $F_1=1$, and $\phi=(1+\sqrt5)/2$. For even $n$, in every representation $n=p+F_i+F_j$ with $p$ odd, exactly one Fibonacci term is even. Count both orders, with $i,j\ge2$ as in A154257.

Fix the period $L=2880$. The certificate specifies an even class $R$ modulo $M$, where $M$ is twice the product of 27 distinct odd primes. It verifies $(F_L,F_{L+1})=(0,1)\pmod M$. Among pairs of indices modulo $L$ with $F_i$ even and $F_j$ odd it counts exactly

$$
C=265766\quad\text{with}\quad\gcd(R-F_i-F_j,M)=1.
$$

This is a finite computation. The next step turns it into a statement about arbitrarily large integers. For each index class, the number of positive indices $i$ with $F_i\le X$ is $(\log X)/(L\log\phi)+O_L(1)$, by Binet’s formula. For a compatible ordered pair, the prime must lie in one prescribed reduced class modulo $M$. The prime number theorem in arithmetic progressions gives at most $(1+o(1))X/(\varphi(M)\log X)$ choices, uniformly over the finitely many classes. For an incompatible pair the prime divides $M$. These exceptional primes contribute only $O_M((\log X)^2)$ representations in total.

The same leading count gives a lower bound. Restrict both Fibonacci terms to at most $X/(2\log X)$ and restrict $p$ to at most $X-X/\log X$. This loses $O_L(\log\log X)$ indices per class and leaves the prime asymptotic unchanged. Every sum now lies below $X$. On dividing by the number of target integers in the progression, the mean representation count is therefore asymptotic to $K\log X$, where

$$
K=\frac{2C}{L^2(\log\phi)^2}\frac{M}{\varphi(M)},\qquad
1.763169143795<K<1.763169143796.
$$

The factor 2 accounts for both orders. The interval for $K$ follows from rational bounds for the logarithm. Since the average of $\log n$ in this progression is asymptotic to $\log X$, the lower limit of the normalized count over all integers is at most $K$. Counting $F_1=1$ separately adds only $O_M(1)$ to the mean. The disproof applies to both index conventions. [Exact CRT and interval checker](fibonacci_pairs.py) · [Sun’s December summary](https://listserv.nodak.edu/cgi-bin/wa.exe?A2=NMBRTHRY;a9e706e.0812)

## A Lucas number and a Catalan number

Let $L_0=2$, $L_1=1$ be the Lucas sequence, and $C_j=\binom{2j}{j}/(j+1)$ the Catalan numbers. Put $R=16180349231$ and $M=21811618290$. For every even Lucas number $L_{3i}$, the integer $R-L_{3i}$ shares an odd prime factor with $M$. To check all indices, start with $V_0=2$, $V_1=4$ and iterate $V_{i+2}=4V_{i+1}+V_i$ modulo $M$ for 240 steps. The pair returns to its initial state and the gcd exceeds one at each step. Odd Lucas terms give an even difference from $R$. [Cover checker](catalan_covers.py)

For each odd prime $q$, the number of indices $j\le T$ with $q\nmid C_j$ is $O_q(T^{\alpha_q})$, where $\alpha_q=\log_q((q+1)/2)<1$. Indeed, by Kummer’s theorem the valuation of $\binom{2j}{j}$ counts the carries in $j+j$ in base $q$. If $t=v_q(j+1)$, the last $t$ digits of $j$ are $q-1$ and force $t$ carries. Nondivisibility requires no further carry. Above the trailing digits each unrestricted digit has at most $(q+1)/2$ choices. Summing over the possible trailing lengths gives the estimate. For $q=2$ the exceptions are precisely $j=2^h-1$. Divisibility of Catalan numbers by prime powers is classical. [Alter and Kubota](https://www.sciencedirect.com/science/article/pii/0097316573900721)

Now average $p+L_i+C_j=n$ over $n\le X$ in the class $R\bmod M$. There are $O(\log X)$ choices for each index. If $M\mid C_j$, the covering property forces $p\mid M$, contributing $O_M((\log X)^2)$ representations in total. The remaining $j$ number $O_M((\log X)^\alpha)$, with $\alpha=\max_{q\mid M,\ q>2}\alpha_q=\log_{41}21<1$. For each remaining pair $(i,j)$ there are at most $\pi(X)=O(X/\log X)$ primes. Consequently the mean on this progression is $O_M((\log X)^\alpha)$. Markov’s inequality, discarding $n<\sqrt X$, gives $a(n)/\log n\to0$ in relative density on the progression. Nonnegativity gives the asserted lower limit of zero over all integers. [A154940](https://oeis.org/A154940)

The same argument applies to Hou and Zeng’s sum $p+F_i+C_j$ on $208641\bmod 312018$, with $\alpha=\log_{23}12$. Their published question asks for a representation for each $n>4$. This additional estimate describes its frequency. The Fibonacci progression was already published, and Rui-Jing Wang proved that there is also one progression avoiding both binary sums $p+F_i$ and $p+L_i$. Combined with classical Catalan divisibility, Wang’s result gives the zero lower limit for each of the two sums containing a Catalan number. Our explicit certificates give the displayed rates. [Fibonacci progression](https://doi.org/10.1080/00150517.2025.2475883) · [Wang’s joint progression](https://arxiv.org/abs/2506.12047) · [Hou and Zeng’s question](https://oeis.org/A154404)

## How far into the Catalan sequence must we look?

For every sufficiently large $X$, some integer in $[X/2,X]$ has no representation as an odd prime plus a positive Fibonacci number plus one of the Catalan numbers with index $t\le(\log\log X)^{3/2}$. A representation with a larger index remains possible. The proof combines an explicit progression, digit restrictions in two prime bases, and a theorem on gaps in prime sumsets. [Proof and connection to Erdős problem 32](hou_zeng.md) · [Integer certificate](hou_zeng_certificate.py)

A stronger result gives arbitrarily long runs of integers in a fixed progression where every representation must also use an even Catalan number. Its index must stay more than $(\log\log X)^{1/5}$ away from every power of two, while satisfying the same lower bound above. The full existence question remains open. [Proof of the simultaneous restrictions](catalan-window/catalan-window.md) · [Independent standard-library verifier](catalan-window/audit.py)

## A power of two and a prime

Sun asked whether every integer $n>1$ can be split into $n=k+m$ so that $2^k+m$ is prime. We prove an unconditional lower density above **21.41385%**. In every fixed residue class, a positive proportion of integers even have at least $r$ different splits, for each fixed $r$. The existence question for every integer remains open. [Proofs and reproducible checks](sun-power-shift/README.md)

## Reproduction

Use Python 3.9 or later. The four commands below run offline with the standard library.

```sh
python3 -IB fibonacci_pairs.py
python3 -IB catalan_covers.py
python3 -IB hou_zeng_certificate.py
python3 -IB catalan-window/audit.py
```

Research and publication by [Gh0stBlock](https://github.com/Gh0stBlock), with Codex-assisted computation and an independent Codex proof review. The calculation supplies finite certificates. The asymptotic conclusions also use the mathematical arguments above.
