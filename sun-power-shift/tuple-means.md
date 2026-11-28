# A convergence rate for the singular series of power-of-two shifts

Let $c_j=2^j-j$ and let $r$ be fixed. Sample an ordered tuple of distinct indices from $1$ through $K$ uniformly. For a prime $p$ write $v_p$ for the number of distinct residues of their shifts. The usual singular series $S$ is the product of $(1-v_p/p)/(1-1/p)^r$. For every $0<\\varepsilon<1/2$,

$$
\\mathbb E S = 1+O_{r,\\varepsilon}((\\log K)^{-1/2+\\varepsilon}).
$$

The same conclusion holds in fixed positive-length index boxes after normalization by the number of distinct tuples in the box. The estimates below use the pair divisor bound in the [companion note](README.md#mean-value). The argument follows the finite Euler product approach of Gallagher and Kowalski, applied to the shifts $2^k-k$. [Gallagher (1976)](https://www.cambridge.org/core/journals/mathematika/article/on-the-distribution-of-primes-in-short-intervals/DCE557AC8750333E68426FCEEC11858C) · [Kowalski (2008)](https://arxiv.org/abs/0805.4682)

## Prime divisors in a pair difference

For $D=c_j-c_i>0$ and $h=j-i$ we have $D=2^i(2^h-1)-h$. For an odd prime $p$ put $o_p=\\operatorname{ord}_p(2)$. If $p\\nmid 2^h-1$, the index $i$ lies in at most one residue class modulo $o_p$ when $p\\mid D$. If $p\\mid 2^h-1$, we must have $p\\mid h$. Summing first over $h$ gives

$$
\\mathbb P(p\\mid D)\\ll 1/o_p+1/p+1/K.
$$

For $P<p\\le 2P$ and $O\\le o_p<2O$, all such primes divide the product of $2^j-1$ for $j\\le 2O$. Its logarithm is $O(O^2)$, so at most $O(O^2/\\log P)$ such primes occur. Summing over dyadic orders up to $\\sqrt P$ gives a total of $O(P^{-1/2}/\\log P)$ for the weights $1/(p o_p)$. The larger orders have the same total bound by the prime number upper bound $\\pi(2P)\\ll P/\\log P$. Dyadic summation in $P$ now gives $\\sum_{p>y}1/(p o_p)\\ll y^{-1/2}$.

Since $D<2^K$, primes greater than $K^2$ dividing $D$ contribute at most $1/K$ to the reciprocal sum, uniformly. For $2<y<K^2$ it follows that

$$
\\mathbb E \\sum_{p>y,\\ p\\mid D}1/p
  \\ll y^{-1/2}+ (1+\\log\\log K)/K .
$$

The same upper bound, with a constant depending on the box, follows by positivity for pairs in fixed positive-length intervals of indices. The case of reversed indices follows by symmetry.

## Truncation and finite local means

Let $S_y$ be the Euler product restricted to $p\\le y$. For $y>2r$ any zero factor is already present in $S_y$. On nonzero tuples put $L=|\\log(S/S_y)|$, and set $L=0$ on the others. Each individual logarithm above $y$ is $O_r(p^{-2})$ unless some pair of shifts collides modulo $p$, when it is $O_r(p^{-1})$. The last bound in the preceding section gives $\\mathbb E L\\ll_r y^{-1/2}+(1+\\log\\log K)/K$. Also $L\\ll_r 1+\\log\\log(3K)$ pointwise by Mertens' upper bound up to $K^2$ and the estimate beyond $K^2$.

For every fixed finite $b>1$, both $S$ and $S_y$ have bounded $b$th moments, uniformly in $K$ and $y$. In fact each is bounded by a constant times
$$
\\prod_{i<j}\\prod_{p\\mid |c_i-c_j|,\\ p>2r}(1+C_r/p)
$$
where the pairs are within the tuple. Hölder reduces each moment to the two-index bound for a fixed exponent of this last pair product. Expand it over squarefree divisors with prime weight $(1+C_r/p)^{b\\binom r2}-1\\ll_{b,r}1/p$ and apply the companion note's uniform divisor-tail bound. For $r=1$ the assertion is immediate. The marginal distribution of a pair in the full tuple of distinct indices is uniform over distinct pairs. Fixed boxes only multiply upper bounds by constants.

Choose $y=c\\log K$ with sufficiently small fixed $c>0$. Since $|S-S_y|\\le(S+S_y)L$, Hölder with exponents $b$ and $b/(b-1)$, the first-moment bound on $L$ and its pointwise bound give
$$
\\mathbb E |S-S_y| \\ll_{b,r} (\\log K)^{-(1-1/b)/2}(1+\\log\\log(3K))^{1/b}.
$$

The product of primes up to $y$ is $Q$. The shifts are uniform modulo $Q$ over a full period $T$ divisible by $Q$ and by all the orders $o_p$ for odd $p\\le y$. This follows by the increasing-prime induction in the companion note, starting with parity. Take $T=\\operatorname{lcm}(Q,\\operatorname{lcm}(1,\\dots,\\lfloor y\\rfloor))$. Elementary Chebyshev estimates give $T\\le\\exp(Cy)\\le K^{1/2}$ with $c$ small. The empirical distribution of each index modulo $T$ on a positive-length interval of order $K$ has total variation distance $O(T/K)$ from uniform. Distinctness changes the product sampling law by $O_r(1/K)$, and $S_y\\le\\prod_{p\\le y}(1-1/p)^{-r}\\ll_r(\\log(2y))^r$. Under independent uniform residues the mean of $S_y$ is exactly one. At each prime, averaging over an independent residue gives $\\mathbb E(1-v_p/p)=(1-1/p)^r$, and CRT separates the primes. Thus $\\mathbb E S_y=1+O_r(K^{-1/2}(\\log(2y))^r)$, with box-dependent constants for fixed boxes. Take $b$ sufficiently large in the preceding bound to conclude.

## A conditional distribution law

Let $K=\\lfloor\\log_2(N/(\\log N)^2)\\rfloor$. Suppose that, for every fixed $r$, the uniform prime-tuple asymptotic holds for all distinct $k_1,\\ldots,k_r\\le K$ on $N/(\\log N)^2<n\\le N$: the joint count divided by $N/(\\log N)^r$ equals $(1+o_r(1))S+o_r(1)$ uniformly. The normalized $r$th factorial moment of the number of prime values $n+c_k$, with $1\\le k\\le K$, then tends to $(1/\\log 2)^r$. This is the factorial moment sequence of the Poisson law of mean $1/\\log 2$, which is determined by its moments. The omitted initial interval has vanishing relative size, so the distribution conclusion also holds with $n$ sampled uniformly from $[1,N]$. In particular the fraction with a witness in this logarithmic index range tends conditionally to $1-\\exp(-1/\\log 2)$. Indices above the cutoff remain available in Sun's original conjecture.
