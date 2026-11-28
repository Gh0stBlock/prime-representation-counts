# Prime witnesses above the logarithmic cutoff

Put $L=\log X$, $u=1/\log 2$, $c_k=2^k-k$, and take $X/L^2<n\le X$. Choose the disjoint sets of indices

$$ I=\{1\le k\le\lfloor\log_2(X/L^2)\rfloor\},\qquad J=\{\lceil\log_2 X\rceil+1\le k\le\lfloor T\log_2 X\rfloor\}. $$

Write $R_0,R_1$ for their counts of prime witnesses and $Y=R_0+R_1$. All indices used satisfy $k<n$ for large $X$. Expectations below mean sums divided by $X$, with zero counts outside this interval. For every fixed $1<T<30/17$, write $v=(T-1)u$ and $h=u\log T$. Then

$$\mathbb E R_0\to u,\quad \mathbb E R_1\to h,\quad \limsup\mathbb E [Y(Y-1)]\le 4u^2+8uv+8v^2.$$

Consequently, for $T=267/250$ the lower natural density in Sun's original question is at least

$$\frac{14(u+h)-4u^2-8uv-8v^2}{56}>0.2141385.$$

Indeed $\mathbf1_{Y>0}\ge [14Y-Y(Y-1)]/56$ for all nonnegative integer $Y$, since $(Y-7)(Y-8)\ge0$. The result with just $I$ is already $(12u-4u^2)/42>0.2139729$ by using the integer roots 6 and 7.

The same inequality with $T=2135853/2000000$ gives a lower bound strictly between 0.214138555669653 and 0.214138555669654. The [numerical certificate](verify_moving.py) uses rational bounds for the logarithms. The proof below permits $2k<n$ for every counted witness once $X$ is sufficiently large.

## First moments and the box mean

For $I$ use the ordinary prime number theorem. For $k\in J$ the interval starts at $x=c_k+X/L^2$ and has length $(1-L^{-2})X$. The prime number theorem in short intervals gives $(1+o(1))X/\log(2^k)$ uniformly. Indeed $X\gg x^{17/30+\epsilon}$ with a fixed margin. When the length exceeds $x^{0.99}$, divide it into intervals of length $\asymp x^{0.98}$, distributing the remainder evenly. Their starting points are $\asymp x$, and logarithms are asymptotic throughout. Summing $1/k$ gives $h$. [Guth and Maynard, Corollary 1.3](https://arxiv.org/html/2405.20552v2)

The ordered box mean at the end of [the pair mean](README.md#mean-value) gives an average pair singular series of one in each of $I^2,I\times J,J^2$, excluding the diagonal. Endpoint changes of $o(L)$ are harmless by positivity, sandwiching between boxes with fixed endpoints and then letting their endpoint discrepancy tend to zero. Opposite parities contribute zero.

## Pair bound when one index is small

For pairs in $I^2$ or $I\times J$ the smaller shift is $c_i\le X/L^2$. Write $D=c_j-c_i>0$. The smaller prime $p=n+c_i$ lies below $(1+L^{-2})X=:X'$. Uniformly in the even difference $D$, the count of primes $p\le X'$ for which $p+D$ is also prime and $p> X/L^2$ is at most $(4+o(1))\mathfrak S(D)X/L^2$. We include the derivation because the larger shift can exceed $X$.

Apply the dimension-one upper linear sieve to the primes $p\le X'$ with sifting condition $p+D\not\equiv0\pmod\ell$ for each prime $\ell\nmid D$. Such a prime has local density $1/(\ell-1)$ among the reduced residue classes. Here $2\mid D$. Sifting moduli are coprime to $D$ and the reduced class is $-D$ modulo each such modulus. The Bombieri-Vinogradov theorem with its maximum over reduced classes bounds the sum of absolute sieve remainders by $O_A(X/L^A)$ up to level $D_0=X^{1/2}/L^{B(A)}$. The Rosser upper weights have absolute value at most one. Take $z=D_0^{1/2}$ and use the upper linear sieve function $F(2)=e^\gamma$. The dimension-one sieve hypothesis has absolute constants, since deleting primes only decreases the relevant inverse products. Moreover

$$\prod_{\ell<z,\ \ell\nmid D}\!\left(1-\frac1{\ell-1}\right)\le (1+o(1))\,\frac{e^{-\gamma}\mathfrak S(D)}{\log z}.$$

This follows from Mertens' product and the baseline twin-prime Euler product. Inserting the missing factors at primes of $D$ above $z$ only increases the right-hand side. Since $p+D>z$ on our $n$-interval, every desired pair survives. The displayed constant follows from $\log z\sim L/4$. This gives the same normalized constant as Han and Yu's equation (5). [Han and Yu, Section 3](https://arxiv.org/html/2605.15758v1) [Ford, Sieve Methods](https://ford126.web.illinois.edu/sieve2023.pdf)

## Both shifts large

For any two shifts and an interval of length at most $X$ in which both prime candidates exceed $\sqrt X$, the elementary large sieve gives $(8+o(1))\mathfrak S(D)X/L^2$, uniformly in the even difference $D$. For clarity, take $Z=\sqrt X/L$, let $\nu_p$ count the distinct forbidden classes ($1$ if $p\mid D$, $2$ otherwise), and write

$$ G_D(Z)=\sum_{d\le Z}\mu^2(d)\prod_{p\mid d}\frac{\nu_p}{p-\nu_p}.$$

Montgomery's sieve bound is $(X+Z^2)/G_D(Z)$. With $G_2$ denoting difference 2, one has $G_D(Z)\ge G_2(Z)/f(D)$, with $f$ defined in [the pair mean](README.md#mean-value). To see this, normalize the subset weights over primes $p\le Z$ to product probability measures; their inclusion probabilities are $\nu_p/p$. The difference-$D$ random squarefree integer can be coupled as a divisor of the difference-2 random integer by the common-uniform coupling at each prime. The event that the product is at most $Z$ thus has greater probability under the difference-$D$ measure. The ratio of the baseline mass to the difference-$D$ mass is $\prod_{2<p\le Z,p\mid D}(p-1)/(p-2)\le f(D)$.

Finally $G_2(Z)\sim (\log Z)^2/(4C_2)$. The Dirichlet series of its summands is $\zeta(1+s)^2 H(s)$, where the Euler product of $H$ converges absolutely in a neighborhood of $s=0$ and $H(0)=1/(2C_2)$. This follows by cancelling the linear terms $2/p$ in the odd-prime Euler factors, leaving $O(p^{-2+2|\Re s|})$. Convolution with the coefficients of $H$ and $\sum_{m\le z}\tau(m)/m\sim\frac12\log^2 z$ gives the asserted asymptotic. This proves the uniform bound. Summing the two pair estimates with the box means proves the factorial moment inequality. [Large sieve formulation, Elsholtz's paper with Croot](https://ecroot.math.gatech.edu/gallagher.pdf)

## What an extension to arbitrary polynomial scales would imply

Here is a precise conditional statement. For every fixed $T>1$ assume the correct prime first moments and an upper prime-pair asymptotic on this family of moving intervals. More explicitly, put $a_i=1/[L\max(1,i/(uL))]$. For $1\le i\le TuL$ assume the single counts on the above $n$-interval are $(1+o_T(1))Xa_i$ and the pair counts for distinct indices of the same parity are at most $(1+o_T(1))X\mathfrak S(c_j-c_i)a_i a_j$, uniformly. The hypotheses involve intervals of length $X$ at height up to $X^T$, even when $T$ is arbitrarily large. The weighted box mean gives $\mathbb E Y\to\lambda_T=u(1+\log T)$ and $\limsup\mathbb E[Y(Y-1)]\le\lambda_T^2$ for the full $TuL$ indices. Approximate the bounded continuous weight by step functions to apply the box result. Thus the variance has limsup at most $\lambda_T$ and the indicator of $Y>0$ has lower mean at least $\lambda_T/(1+\lambda_T)$. Letting $T\to\infty$ gives natural density one under these hypotheses. The source's numerical 0.5906 ceiling concerns a smaller cutoff and its pair method. Even this conditional argument would allow a zero-density exceptional set in the unrestricted conjecture.
