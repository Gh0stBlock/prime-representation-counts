# Many prime witnesses for Sun's shifts in every fixed progression

Write $c_k=2^k-k$. Fix an integer $m\ge1$, a modulus $Q\ge1$, a class $a\pmod Q$, and a real $0<\epsilon<5/12$. For all sufficiently large $X$, uniformly for $X^{7/12+\epsilon}\le H\le X$, at least $c_{m,Q,\epsilon}H/Q$ integers $n\in[X,X+H]$, $n\equiv a\pmod Q$, have **at least $m$ distinct indices** $1\le k\le (\log_2 X)/10$ with $n+c_k$ prime. The constant is strictly positive. The finite number of classes permits the same constant for all $a$ at fixed $Q$. In particular the conclusion holds in positive lower relative natural density in each fixed progression. All these indices satisfy $2k<n$ for large $X$.

The proof adapts Xiao-Hui Yan's rough-shift moment and tuple-counting argument for Romanoff representations. The sequence-specific input is the averaged divisor estimate for differences $c_j-c_i$ proved in [the pair mean](README.md#mean-value). The short-interval and progression assertions use Maynard's general linear-form result. [Yan, Sections 2 and 3](https://arxiv.org/html/2610.13691v1) [Maynard, Theorems 3.1 and 3.4 and their proofs](https://doi.org/10.1112/S0010437X16007296)

## Uniform supply of prime-rich tuples

Here are the precise features of Maynard's argument needed below. Fix $m,Q$ and $0<\eta<1/100$. There exist an integer $d$, numbers $\rho,c>0$, and $x_0$, depending only on these fixed parameters, with the following property. Let $x\ge x_0$, $x^{7/12+\eta}\le y\le x$, and suppose that the $d$ distinct forms

$$ L_i(t)=Qt+b_i,\qquad 1\le b_i\le x^{1/10}, $$

are admissible, meaning no prime divides their product for all $t$. Then at least $cy/(\log x)^d$ integers $t\in[x,x+y]$ have at least $m$ prime values, with **every** $L_i(t)$ free of prime factors at most $x^\rho$.

For $Q=1$ and $y=x$ this is Yan's Lemma 2.4 directly, taking a smaller roughness exponent if needed. To check the generalization, Maynard's proof of Theorem 3.4 uses $B=1$, the integer interval as the ambient set, and the full set of primes. Its short-interval distribution estimate (6.26) verifies Hypothesis 1 with a fixed positive level for this family. More explicitly for the prime condition, the shift $b_i$ sends the interval to one starting at $Qx+b_i\asymp_Q x$ of length $Qy$. Since $(Q,b_i)=1$ by admissibility, restricting $t$ to a residue modulo $v$ amounts to a reduced prime class modulo $Qv$ whenever $(Qt+b_i,v)=1$. There are $\varphi(Qv)/\varphi(Q)$ allowed classes. Apply (6.26) with a smaller positive level, so the fixed factor $Q$ is absorbed. Use the same estimate at modulus $Q$ to replace the main term by the actual count in the specified class at $Q$, with $\sum_{v\le x^\theta}\varphi(Q)/\varphi(Qv)\ll_Q\log x$. The error has arbitrarily many powers of $\log x$ to spare. The margin in $y$ allows the distribution theorem to be applied with $\eta/2$ at the translated starting points. The unweighted interval counts have errors $O(1)$ per residue class. The normalized single-prime supply in Theorem 3.1 is bounded below by a fixed positive constant, since each form has $(1+o(1))Qy/(\varphi(Q)\log x)$ prime values. These estimates are uniform in the allowed intercepts. This is the specialization to fixed leading coefficient of the hypotheses already verified in the proof of Theorem 3.4.

The roughness is retained in the **proof** of Maynard's Theorem 3.1. Its weighted sum (6.2) charges a full tuple-size penalty for a prime divisor below $x^{\rho_0}$ in any form. Since $B=1$ there is no excluded prime. Choosing $d$ sufficiently large in terms of $m$ and the fixed distribution level, and the fixed $\rho_0>0$ there sufficiently small, (6.10) bounds the weighted sum below by $\gg y(\log x)^d$. On its positive support at least $m$ forms are prime and none has such a divisor. There each point weight is $\ll_{m,Q,\eta}(\log x)^{2d}$ by (6.3), while the signed factor is at most $d$. This gives the stated lower count uniformly in the tuple. Take $0<\rho<\rho_0$ to include the endpoint in the small-prime exclusion. [Maynard, equations (6.2) to (6.10) and the short-interval estimate (published (6.26), arXiv (6.28))](https://arxiv.org/pdf/1405.2593)

## Rough values have bounded moments

Set $K=\lfloor(\log_2 x)/20\rfloor$ and $P(z)=\prod_{p\le z}p$. For $0\le a<Q$ define

$$U(t)=\#\{1\le k\le K:(Qt+a+c_k,P(x^\rho))=1\}.$$

For every fixed positive integer $s$,

$$ \sum_{x\le t\le x+y}U(t)^s\ll_{s,Q,\rho,\eta}y. $$

Expand by the number $r\le s$ of distinct indices in a term. Repetitions contribute only a fixed combinatorial multiplier. For an $r$-tuple let $\nu_p$ be the number of excluded $t$ residues modulo $p$. If a prime $p\le x^\rho$ covers all classes, its contribution is zero. At $p\nmid Q$ there is one root for each distinct $c_k\bmod p$. At $p\mid Q$ the tuple either vanishes identically modulo $p$ in at least one coordinate, or this prime imposes no restriction. The fixed-dimensional upper-bound sieve for residue classes bounds the count by

$$\ll_{r,Q,\rho,\eta} y\prod_{p\le x^\rho}(1-\nu_p/p).$$

For an explicit justification of uniformity, sieve first only up to $z'=y^\beta\le x^\rho$, with $\beta>0$ a sufficiently small fixed number depending on $s,\rho$. The squarefree remainder at modulus $v$ is bounded by $r^{\omega(v)}$. At level $y^{1/3}$ their absolute sum, even with a further fixed divisor weight, is $O_s(y^{1/3}(\log y)^{O_s(1)})$. The dimension-$r$ upper beta sieve applies with a fixed sufficiently large sifting parameter. The product to $z'$ is at most a fixed multiple of that to $x^\rho$ by Mertens, since $\log y\asymp\log x$ and $\nu_p\le r$ at all sufficiently large primes. If a small prime covers all classes it is already included at $z'$ for large $x$. [Yan, proof of Lemma 2.3](https://arxiv.org/html/2610.13691v1) [Ford, Sieve Methods](https://ford126.web.illinois.edu/sieve2023.pdf)

Mertens' product and the local count bound the displayed count by

$$\ll_{r,Q,\rho,\eta} \frac y{(\log x)^r}\prod_{1\le i<j\le r}\prod_{p>2,\ p\mid c_{k_i}-c_{k_j}}(1+C_r/p).$$

Indeed primes outside $2Q$ exceeding $2r$ with no collision satisfy $(1-r/p)(1-1/p)^{-r}\le1$. A collision increases the ratio by at most $1+C_r/p$. Finitely many primes are absorbed into the constant. For $r=1$ the product is empty. For $r\ge2$ Hölder on the pair factors reduces their average to the bounded pair mean with prime weights $(1+C_r/p)^{\binom r2}-1\ll_r 1/p$. The uniform divisor-tail lemma of [the pair mean](README.md#mean-value) gives this bound, including contributions from large prime factors. Thus the sum of the displayed product over distinct indices is $O_r(K^r)$, proving the asserted moment bound since $K\ll\log x$.

## Counting and controlling multiplicity

Let $W=\operatorname{rad}(Q)\prod_{p\le d,\ p\nmid Q}p$. Choose a residue $b\bmod W$ with $b\equiv 1-a\pmod{\operatorname{rad}(Q)}$, with the evident convention for $Q=1$. The finite-modulus equidistribution proof gives $(1/W+o(1))K$ indices $k\le K$ with $c_k\equiv b\pmod W$. The parity component is $c_k\equiv k\pmod2$. The values $c_k$ are strictly increasing. Each $d$-element subset of these indices gives an admissible family $L_i(t)=Qt+a+c_{k_i}$. At primes dividing $Q$ every form is a unit. At any other prime $p\le d$ the forms have the same root; at $p>d$ they exclude at most $d$ classes. All intercepts are positive and bounded by $Q+x^{1/20}\le x^{1/10}$ for sufficiently large $x$.

Let $N(t)$ count the selected subsets on which every value is rough and at least $m$ values are prime. The prime-rich tuple estimate gives $\sum_t N(t)\gg K^d y/(\log x)^d\gg y$. Each counted subset is chosen from the $U(t)$ rough indices, so $N(t)\le U(t)^d$. The moment bound gives $\sum_t N(t)^2\ll y$. Cauchy-Schwarz therefore gives $\gg y$ distinct $t$ with $N(t)>0$, each giving $m$ different prime witnesses at $n=Qt+a$.

Finally take $x=\lceil(X-a)/Q\rceil$ and restrict $t$ to the subinterval of $[x,\lfloor(X+H-a)/Q\rfloor]$ of length $y=\min(x,\lfloor(X+H-a)/Q\rfloor-x)$. It satisfies $y\asymp H/Q$ and $y\ge x^{7/12+\eta}$ for a sufficiently small fixed $0<\eta<\min(\epsilon/2,1/100)$. Our $K$ is at most $(\log_2 X)/10$ for large $X$. This proves the theorem. In particular $H$ comparable to $X$ yields the positive lower density claim. The proof provides positive lower density for each fixed $m$ and allows exceptional single targets. It does not solve the paid assertion for every $n>1$.
