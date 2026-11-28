# How often can a power of two produce a prime?

Zhi-Wei Sun asked whether every integer $n>1$ admits a split $n=k+m$ into two positive integers for which $2^k+m$ is prime. For example, $8=3+5$ works because $2^3+5=13$.

We prove an exact mean value for the prime-pair singular series of the shifts $c_k=2^k-k$. This answers the mean-value question underlying Han and Yu's density estimate. Their unconditional bound of 7.34% for the lower density of integers admitting such a split improves to more than **21.41385%**. The lower density means the limit inferior of the fraction of represented integers among $1,\ldots,N$ as $N$ tends to infinity. The proof permits the additional restriction $k<m$. Whether every $n>1$ has a representation remains open. [Sun, Conjecture 3.6(i)](https://arxiv.org/pdf/1211.1588#page=10) · [Han and Yu, Theorems 1 and 2](https://arxiv.org/html/2605.15758v1)

The moving-interval estimate gives the stated density. A second theorem shows that, for each fixed positive integer $m$, a positive proportion of integers in every fixed arithmetic progression have at least $m$ different splits. For a fixed modulus $Q$ and $0<\epsilon<5/12$, this holds even on every sufficiently large interval $[X,X+H]$ with $X^{7/12+\epsilon}\le H\le X$. The positive proportion may depend on $m,Q,\epsilon$. [Density bound](moving-intervals.md) · [Many-witness theorem and proof](many-witnesses.md)

The singular series also has mean one for every fixed tuple size, under the ordered-tuple normalization. The proof gives a quantitative error term. Its application to a Poisson distribution for the count requires an additional hypothesis on prime tuples. [Higher-order mean](tuple-means.md)

## Mean value

Write $c_k=2^k-k$, let $C_2=\prod_{p>2}(1-1/(p-1)^2)$, and put $g(d)=\prod_{p\mid d}(p-2)^{-1}$ on odd squarefree integers and zero elsewhere. Take $g(1)=1$ and define $f(D)=\sum_{d\mid D}g(d)$. For even $D$ the prime-pair singular series is $2C_2 f(D)$ and for odd $D$ it is zero. We prove

$$\Phi_K=\frac{2C_2}{K^2}\sum_{1\le i<j\le K,\ 2\mid j-i} f(c_j-c_i)\longrightarrow\tfrac12.$$

Theorem 2 of Han and Yu gives the unconditional lower natural density $1/(4+\log 2)>0.2130$ for the integers with at least one prime witness. Their printed lower bound is 0.0734. The conclusion uses witnesses below $\log_2 N$. An integer-valued moment estimate below improves this constant further. [Han and Yu, Theorems 1 and 2](https://arxiv.org/html/2605.15758v1)

## Uniform divisor tails

The following argument also applies to any nonnegative multiplicative weights $g$ supported on odd squarefree integers with $g(p)\le A/p$, for any fixed $A$. Set $o_b=\operatorname{ord}_b(2)$ and $o_1=1$.

1. The two series $\sum_{a\ge1}g(a)/a$ and $\sum_{b\ge1}g(b)/o_b$ converge. The first has an absolutely convergent Euler product. For the second, every odd prime factor of a modulus of order at most $u$ divides $P_u=\prod_{1\le r\le u}(2^r-1)$, with $\log P_u=O(u^2)$. Thus the sum of $g(b)$ over these moduli is bounded by $\prod_{p\mid P_u}(1+A/p)$. Primes up to $u^3$ contribute $O_A((\log(2u))^A)$ by Mertens' bound. There are $O(u^2)$ remaining prime factors and the sum of their reciprocals is $O(1/u)$. A dyadic decomposition in $o_b$ proves convergence.

2. Uniformly for $1\le D\le 2^K$, take $L=\exp(\sqrt K)$ and $\eta=1/\log K$ for $K$ sufficiently large. Rankin's inequality gives

$$\sum_{d\mid D,\ d>L}g(d)\le L^{-\eta}\prod_{p\mid D}(1+g(p)p^\eta)=o(1).$$

For $p\le K^2$ the product is $O_A((\log K)^{Ae^2})$. For larger primes, $p^{-1+\eta}\le e^2/K^2$ and at most $K$ such primes divide $D$. The factor $\exp(-\sqrt K/\log K)$ dominates both. Also $\sum_{d\le L}g(d)\le\prod_{p\le L}(1+A/p)\ll_A(\log L)^A$. For the large $A$ version, take instead $L=\exp(K^{1/(2\max(A,1))})$. Both the Rankin tail and $K^{-1}\sum_{d\le L}g(d)=o(1)$ then hold. This latter choice works in particular for the actual $g$, with $A=3$.

3. Put $h=j-i$. Then $D=2^i(2^h-1)-h$. For each odd squarefree $d$ factor $d=ab$ with $a=(d,2^h-1)$. If $d\mid D$ then $a\mid h$. Modulo $b$ the coefficient of $2^i$ is invertible, so the number of $i\le K-h$ solving the congruence is at most $K/o_b+1$. For the $+1$ count each $(d,h)$ only once, before relaxing constraints on the factorization. Therefore, for $Y<d\le L$, relaxing the other constraints gives the following upper bound after division by $K^2$:

$$ \sum_{ab>Y}\frac{g(a)}a\frac{g(b)}{o_b}+\frac{1}{K}\sum_{d\le L}g(d). $$

Indeed, the number of $h\le K$ with $a\mid h$ is at most $K/a$, and the actual factorization is coprime. Discarding parity only increases this bound. By 1 and 2 the iterated limit with first $K\to\infty$, then $Y\to\infty$, is zero. This proves uniform integrability of the divisor tail. The truncation before summing the $+1$ terms is essential here.

## The finite factors

For every odd squarefree $d$, the residues $c_k\bmod d$ are uniformly distributed even with the parity of $k$ prescribed. Here is a joint-period proof. Adjoin the prime factors of $d$ in increasing order. With the previous residue and the parity fixed on classes of a period $M$ built from 2 and the previous primes and their orders, adjoin $o_p\mid p-1$ to $M$ by taking the least common multiple. This refinement preserves the previous outputs. The resulting period is coprime to the new, largest prime $p$. As one takes its $p$ lifts, $2^k$ modulo $p$ is fixed and $-k$ runs through every residue modulo $p$. Each old output therefore receives uniform lifts at $p$. The induction starts with parity. This proves the assertion and gives eventual exact balance over full periods.

Two independent indices of the same fixed parity thus collide modulo $d$ with limiting frequency $1/d$. Ordered indices of both parities contribute $1/(2d)$ relative to $K^2$. Removing the diagonal and requiring $i<j$ gives $1/(4d)$. For each fixed truncation this proves convergence term by term. The uniform divisor tail and the Euler product now yield

$$ \lim\Phi_K=\frac{C_2}{2}\sum_{d\ge1}\frac{g(d)}d=\frac{C_2}{2}\prod_{p>2}\left(1+\frac1{p(p-2)}\right)=\frac12. $$

The same proof works for pairs in rectangular boxes $i/K\in I$, $j/K\in J$ of positive fixed interval lengths if both orders are counted and the diagonal is discarded. For the upper tail, a box is bounded by the entire square; for the truncated factors periodicity gives the product of the interval lengths. In this ordered convention, now including both parities with zero assigned to odd differences, the average singular series relative to the box tends to one.

## From the mean to the density

Set $K=\lfloor\log_2 N-2\log_2\log N\rfloor$ and let $r(n)$ count the indices $1\le k\le K$ for which $n+c_k$ is prime. Write $u=1/\log 2$, with the natural logarithm. The first-moment prime number theorem and the upper-bound prime-pair sieve in Han and Yu give

$$
\frac{1}{N}\sum_{n\le N}r(n)\to u,\qquad
\limsup_{N\to\infty}\frac{1}{N}\sum_{n\le N}r(n)(r(n)-1)\le 4u^2.
$$

For the second inequality the sieve bounds the unordered pair count by $(4+o(1))\Phi_K K^2N/\log^2 N$. The ordered factorial moment counts each pair twice and $\Phi_K\to 1/2$. Uniformity is only needed for shifts $c_k\le N/\log^2 N$. [Han and Yu, Sections 3 and 4](https://arxiv.org/html/2605.15758v1)

For every nonnegative integer $r$,

$$
\mathbf{1}_{r>0}\ge \frac{12r-r(r-1)}{42}.
$$

For $r>0$ this is $(r-6)(r-7)\ge0$. At $r=0$ equality holds. Averaging yields a lower density of at least

$$
\frac{12u-4u^2}{42}=0.2139729658\ldots .
$$

For $n>2K$, every witness counted has $k<n-k$. Discarding the first $2K$ integers changes the proportion by $o(1)$.

## Reproduction

The proof above is analytic. Run `python3 verify.py` in this directory to check the finite congruence counts, including periods sharing prime factors, the unordered-pair normalization and four weighted divisor-tail inequalities.

Run `python3 -IB verify_moving.py` to reproduce the rational enclosures for the density bounds and 704 checks of the sieve comparison. Run `python3 -IB check.py` for the full-period distributions and the admissibility tests used with the many-witness theorem. All three checkers use the Python standard library. A second Codex agent independently reviewed the mathematical proofs. These notes have not undergone journal peer review.
