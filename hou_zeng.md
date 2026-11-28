# How large a Catalan number can a prime representation require?

In January 2009, Qing-Hu Hou and Jiang Zeng asked whether every integer $n>4$ can be written as $p+F_s+C_t$, with $p$ an odd prime, $F_s$ a positive Fibonacci number, and $C_t=\binom{2t}{t}/(t+1)$. The following theorem puts a lower bound on the Catalan index that such a representation can require. All logarithms are natural. [Original question and prize, Conjecture 1.13 and Remark 1.14](https://arxiv.org/pdf/0901.3075#page=5)

**Theorem.** For every sufficiently large $X$, there is an integer $n\in[X/2,X]$ for which no such representation uses $t\le(\log\log X)^{3/2}$. All these integers can be chosen in one fixed arithmetic progression.

Thus any proposed proof using only a fixed list of Catalan numbers misses integers at arbitrarily large scales. Whether every such integer has a representation with a larger Catalan index remains open.

## A progression with two prime divisors for every even Fibonacci term

Take the odd class $R\bmod M$ given by

~~~text
R =   14697790551030878285697113040806793285124421814729
M = 4079185997709272305231473133911649596835217972212830
~~~

Write $d_p=\log_p((p+1)/2)$ for each odd prime divisor of $M$. For every $j$ there are two distinct such primes $p_j,q_j$ dividing $R-F_{3j}$ with

$$
d_{p_j}+d_{q_j}-1\le b,\qquad b=647/1000.
$$

Here $j$ is taken modulo 240. The checker verifies all 19 odd factors of $M$ by trial division, advances the Fibonacci pair through 720 ordinary steps, and checks its return to $(0,1)$ modulo $M$. Each exponent bound follows by comparing integer powers. Earlier work gives a progression excluding a prime plus a Fibonacci number and a progression that simultaneously excludes prime-plus-Fibonacci and prime-plus-Lucas sums. Our argument needs two primes with a bound on their digit exponents at each even Fibonacci index. [Certificate](hou_zeng_certificate.py) · [Earlier Fibonacci progression](https://doi.org/10.1080/00150517.2025.2475883) · [Wang's simultaneous progression](https://arxiv.org/abs/2506.12047)

## Counting the surviving shifts

Let $D_p$ consist of the nonnegative integers whose base-$p$ digits are all at most $(p-1)/2$. If $p\nmid C_t$ and $p\nmid t+1$, Kummer's carry criterion for $\binom{2t}{t}$ gives $t\in D_p$. If $p\mid t+1$, the identity $\binom{2t+2}{t+1}=2(2t+1)C_t$ gives $t+1\in D_p$. Consequently, each index with $p\nmid C_t$ belongs to $D_p\cup(D_p-1)$. Also $C_t$ is odd exactly when $t+1$ is a power of two. [Classical Catalan divisibility](https://doi.org/10.1016/0097-3165(73)90072-1)

The set $D_p$ has dimension $d_p$, since it has exactly $((p+1)/2)^k$ members below $p^k$. Distinct primes give multiplicatively independent bases. Theorem B of Glasscock, Moreira and Richter bounds the counting exponent of the intersection of any two translates of these digit sets by $\max(0,d_p+d_q-1)$. Applying it to the four shift choices $0,-1$ gives

$$
\#\{0\le t\le T:p_j\nmid C_t,\ q_j\nmid C_t\}
\ll_\epsilon (1+T)^{b+\epsilon}.
$$

The constant is uniform over the finitely many pairs in the certificate. [Glasscock, Moreira and Richter, Theorem B](https://arxiv.org/pdf/2007.05480)

Let $E$ be the set of sums $\ell+F_s+C_t$ with $\ell$ a prime divisor of $M$. In any interval of length $H\ge2$, there are $O_M(\log^2(2+H))$ members of $E$. To see this, fix $\ell$ and translate the interval to $[x,x+H]$. For $x\le2H$, each term has $O(\log(2+H))$ choices. For $x>2H$, one term lies in $[x/2,x+H]$, which gives $O(1)$ choices, since each sequence grows geometrically after its first few terms. The other term belongs to an interval of length $H$. Such an interval contains $O(\log(2+H))$ terms of either sequence, by geometric growth.

For $n\equiv R\bmod M$ outside $E$, any representation uses a prime coprime to $M$. If $C_t$ is even, $F_s$ must be even, so $s=3j$. Neither $p_j$ nor $q_j$ can divide $C_t$, since either divisibility would make the prime in the representation equal a divisor of $M$.

Define $B_T$ as the set of shifts $F_s+C_t$ with $0\le t\le T$, retaining all odd $C_t$, and retaining an even $C_t$ only for $s=3j$ with $p_j\nmid C_t$ and $q_j\nmid C_t$. This set includes every eligible shift for a representation outside $E$. Since $F_s\le X$ gives $O(\log X)$ choices and the odd Catalans supply just $O(\log(2+T))$ indices,

$$
|B_T\cap[0,X]|\ll_\epsilon \log X\,(1+T)^{b+\epsilon}.
$$

## Forcing a large Catalan index

Radomskii's block theorem supplies absolute $c>0$ and $X_0$ such that for every set $B$ of nonnegative integers and $X\ge X_0$, some block in $[X/2,X]$ avoids every sum of a prime and an element of $B$. Its length is at least $\lfloor c\log X\log\log X/(|B\cap[0,X]|+1)\rfloor$ whenever this is positive. The uniformity allows $B=B_T$ to vary with $X$. [Radomskii, preprint v3, Theorem 1.1](https://arxiv.org/html/2610.14127v3)

Set $T=(\log\log X)^{3/2}$. Choose $\epsilon>0$ so that $\tfrac32(b+\epsilon)<1$. The block length $H$ tends to infinity. It contains at least $H/M-1$ members of $R\bmod M$, whereas it contains only $O_M(\log^2(2+H))$ members of $E$. For sufficiently large $X$ one class member lies outside $E$. A representation of that number with $t\le T$ would put it in the excluded prime sumset. This proves the theorem. The same argument works with every fixed exponent $\eta<1000/647$ in place of $3/2$, for $\eta>0$.

## A conditional implication for Erdős problem 32

If Hou and Zeng's conjecture holds for every sufficiently large member of this progression, then the primes have an asymptotic additive complement $A$ with $A(X)\ll_\epsilon(\log X)^{1+b+\epsilon}$. In particular this implies an affirmative answer to the part of Erdős problem 32 that asks for $A(X)=o((\log X)^2)$. [Erdős problem 32](https://www.erdosproblems.com/32)

Indeed, let $B$ retain the same shifts as $B_T$ without the index bound. Since $C_t\le X$ implies $t=O(\log X)$, we have $B(X)\ll_\epsilon(\log X)^{1+b+\epsilon}$. Fix $H$ large enough that every interval of length $H$ contains a class member outside $E$, using the uniform interval bound above. For each sufficiently large $n$, such a member $m\in[n-H,n]$ is representable by hypothesis, and $m=p+b'$ with $b'\in B$. The finite union $A=B+\{0,\ldots,H\}$ therefore works.

Computations and proof prepared under [Gh0stBlock](https://github.com/Gh0stBlock) with Codex assistance and an independent Codex check of the argument. The conjecture about every $n>4$ and the stated reward for its first explicit counterexample remain separate from the index bound proved here.
