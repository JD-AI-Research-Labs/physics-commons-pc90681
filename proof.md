# A short interval of Sak's long-range regime for the two-dimensional Ising model

Consider the exact interaction $J(x)=\|x\|_1^{-2-\sigma}$ for $x\ne0$ in [PC-90681](https://github.com/OpenRSI-Foundation/physics-commons/issues/5310). The Gibbs exponent at zero field is $\sum_{\{x,y\}}\beta J(x-y)s_xs_y$ with each pair counted once. Let $G$ denote the critical free two-point function from the origin. Write $|x|=\|x\|_\infty$, $B_s=\{x:|x|\le s\}$ and $X_s=\sum_{B_s}G(x)$.

**Theorem.** Set $\delta=2^{-15}$. For every fixed $\sigma>1$ there is $c_\sigma>0$ such that
$$
 G(x)\ge c_\sigma |x|^{-2+\min(\sigma,1+\delta)}\qquad (x\ne0).   \tag{1}
$$
In particular for $1<\sigma\le 1+\delta$,
$$
 c_\sigma |x|^{-(2-\sigma)}\le G(x)\le C_\sigma |x|^{-(2-\sigma)} .
$$
Thus the exponent in the question exists and equals $2-\sigma$ on that interval. More generally, $2-\sigma\le\eta_-\le\eta_+\le1-\min(\sigma-1,\delta)$ for $1<\sigma<2$. The value of $\delta$ is only a conservative choice for a proof of a positive interval.

The key is a conflict between two estimates for linear prediction from a thin square shell. At a scale $s$ with $X_s=o(s^\sigma)$, the long bonds that cross the shell without touching it have little effect. The remaining bonds force a substantial prediction. At a scale where $X_m$ grows too slowly up to $X_s$, the Fourier mass is too large to permit such a prediction. We use a test function agreeing with the covariance row on the four sides of the square to quantify this second statement.

The prediction argument builds on the exact observation comparison in [Huang, Proposition 7.1](https://hexagonmath.org/2612.01421v1) and the use of a plane to control growth in [Nihilist Narwhal, §§3–5](https://hexagonmath.org/2612.01832v1). We derive the comparisons used here directly. The long bonds, the boundary test and the exponent extraction are treated below. No assumption on a continuum scaling limit is needed.

## 1. Inputs and choice of scale

Use [Panis, §3.1 example (iii), Proposition 3.2 and Corollaries 3.3 and 3.12](https://arxiv.org/pdf/2309.05797v2). The specified positive summable interaction is reflection positive. In particular with $b(k)=G(k e_1)$ one has
$$
 b(\|x\|_1)\le G(x)\le b(|x|),\qquad b\text{ decreasing}.         \tag{2}
$$
Throughout, monotonicities allow equality. In fact $G$ is decreasing in each absolute coordinate by Proposition 3.2. To compare $G(x)$ and $G(x+e_i)$ with $x_i=k\ge0$, use finite free boxes symmetric about the plane $y_i=k+1/2$. Apply the comparison with the singletons $0$ and $x$ on the same side and then take the bulk limit. For $x=0$ use $G\le1$. Consequently $X_m/(2m+1)^2$ is decreasing for integer $m\ge0$, by averaging successively in the two coordinates. In a **subcritical** free model let $G_\beta$ denote the pair function. Its Fourier transform is nonnegative, even in each coordinate and decreasing in each absolute frequency on $[0,\pi]$, while multiplication by the square of that frequency makes it increasing in that coordinate. Subcritical summability follows from [Duminil-Copin and Tassion, Theorem 2.1](https://arxiv.org/pdf/1502.03050#page=9). At each fixed set of sites the free pairs converge upwards to the critical free pairs as $\beta\uparrow\beta_c$, by Griffiths monotonicity and continuity in each finite volume. In particular we will use frequency comparisons strictly below criticality, even when studying the critical model.

For each fixed $\sigma>1$ we have
$$
 c_\sigma m\le X_m\le C_\sigma m^\sigma\qquad (m\ge1).           \tag{3}
$$
For $1<\sigma<2$ the upper bound follows from Panis (3.53), the pointwise upper bound $C_\sigma |x|^{-(2-\sigma)}$. For $\sigma\ge2$ the volume bound suffices. For the lower bound one can use the finite-set criterion of Duminil-Copin and Tassion (§2.1 and §2.2, proof of Proposition 2.2). At $\beta_c$ their boundary sum for $B_m$ is at least one. Replacing the pairs by the bulk free pairs and $\tanh(\beta_cJ)$ by $\beta_cJ$ yields
$$
 1\le\beta_c\sum_{x\in B_m,\ y\notin B_m}G(x)J(x-y).
$$
Sites in $B_{m/2}$ contribute at most $C_\sigma m^{-\sigma}X_m$. In the outer half $G(x)\le C X_m/m^2$ by (2), summing over an inner $\ell^1$ ball. For a site at depth $k=m-|x|$ the exterior coupling sum is at most $C_\sigma(1+k)^{-\sigma}$. There are at most $C m$ sites at each depth. Summing proves (3), with constants allowed to depend on $\sigma$.

Write $p=\min(\sigma,1+\delta)$. The following three conditions cannot hold along any sequence of dyadic integers $s\to\infty$ at fixed $\sigma>1$:
$$
 \frac{X_s}{s^\sigma}\longrightarrow0,\qquad
 X_{2s}\ge1.99 X_s,\qquad
 X_{s/2^j}\ge 2^{-pj}X_s\quad(0\le j\le N),\qquad N=2^{18}.     \tag{4}
$$
All scales in this display are eventually integers. We first explain how this obstruction proves the theorem.

If $\inf X_r/r^p=0$ on dyadic radii $r\ge1$, take successive records tending to zero. At each record $r$, take the first dyadic $s\ge r$ with $X_{2s}\ge 1.99X_s$. It exists by the linear lower bound of (3). Every intervening step multiplies $X$ by less than $1.99$, so $s$ is still a record for $X_s/s^p$. It satisfies all of (4), a contradiction. Thus $X_r\ge c_\sigma r^p$ on dyadic radii and by monotonicity at all scales.

If (1) fails, there are sites $x$ escaping to infinity with $G(x)=o(|x|^{p-2})$. Take a dyadic $r$ with $\|x\|_1\le r<2\|x\|_1$. For each fixed $A>1$,
$$
 X_{Ar}-X_r\le C_A r^2 G(x)=o(X_r)
$$
by (2) and the lower bound just proved. The first dyadic $s\ge r$ with the required annular gain now has $s/r\to\infty$. The last condition of (4) holds eventually since all of its $N$ preceding steps have gain less than $1.99$. Also
$$
 X_s/s^\sigma\le (X_r/r^\sigma)(s/r)^{\log_2(1.99)-\sigma}\to0
$$
by (3). This again contradicts the obstruction. It remains to rule out (4).

## 2. Bulk prediction from a shrinking shell

Suppose (4) holds. At each $s$ choose $\beta<\beta_c$ close enough that $G_\beta\ge0.999G$ on $B_{2s}$. Keep the **critical** denominator $X_s$ throughout and put $D=X_{2s}/X_s\in[1.99,4]$. For real finitely supported lattice tests write
$$
 [u,v]=\frac{\sum_{x,y}u(x)G_\beta(x-y)v(y)}{s^2X_s}.
$$
The corresponding bracket on a finite graph uses its own pair matrix with the same denominator. For bounded tests of modulus at most one supported on $B_{3s/2}$ the unnormalized covariance row is at most $X_{3s/2}$ everywhere. Indeed, the sum of $G$ on any translate of the box is bounded by the centered sum by separate monotonicity.

Let $\psi(t)=(1-t^2)_+^8$. Write $C_{a,b}$ for an even cutoff equal to one up to radius $a$ and zero beyond radius $b>a$, taking values in $[0,1]$. Specifically set
$$
 C_{a,b}(t)=\frac{\int_{-\infty}^{(a+b-2|t|)/(b-a)}\psi(u)\,du}
                    {\int_\mathbb R\psi(u)\,du}.
$$
On $\mathbb R^2$ put $F(z)=C_{1.49,1.5}(z_1)C_{1.49,1.5}(z_2)$. Split $F_s(x)=F(x/s)$ into its restriction $f_s$ to $B_{s/2}$ and its restriction $g_s$ to the complement. Then
$$
 [f_s,g_s]\ge0.39(D-1),\qquad [F_s,F_s]\le 64                 \tag{5}
$$
eventually. The second bound follows by the row bound and $|B_{3s/2}|\le16s^2$.

For the first bound use displacements $x\in B_{2s}\setminus B_s$. Every translate of a site of $B_{s/2}$ by $x$ lands outside $B_{s/2}$. The normalized overlap $s^{-2}\sum_y f_s(y)g_s(y+x)$ is at least
$$
 l(x_1/s)l(x_2/s)-0.02-O(1/s),\qquad l(u)=\min(1,(2-|u|)_+).
$$
Indeed $l(u)$ is the length of $[-1/2,1/2]$ overlapping $[-1.5,1.5]-u$. Shrinking the latter interval by $0.01$ at each end costs at most $0.01$ in overlap, and lattice rounding costs $O(1/s)$.

Under weights $G(x)$ on the annulus the mean of the product of the $l$'s is at least $5/12-o(1)$. To see this, split the annulus into the two strips where just one absolute coordinate exceeds $s$ and the corners where both do. On a strip the weighted mean is at least $1/2-o(1)$, the unweighted mean in the outer coordinate. In the corners it is at least $1/4-o(1)$. These comparisons follow by positive association under the product law of the two absolute coordinates of a uniform site in the strip or corner region, since both $G$ and the product are decreasing. This elementary inequality follows from the one-dimensional rearrangement inequality by conditioning one coordinate at a time. The corners carry at most $1/3$ of the total weight, by counting sites and comparing the average of $G$ there to the average in either strip by the same monotonicity. Using $G_\beta\ge0.999G$ gives (5).

Put $\epsilon_s=(X_s/s^\sigma)^{1/(2\sigma)}$ and let $S_s$ consist of sites at maximum-norm distance at most $\epsilon_s s+1$ from the boundary of the continuous square of radius $s/2$. Denote by $b_s$ the coefficients of the optimal linear predictor of the spin sum with coefficients $F_s$ from the spins in $S_s$, extended by zero elsewhere. We claim
$$
 \tfrac34(D-1)\le E_s:=[b_s,F_s]=[b_s,b_s]\le 64               \tag{6}
$$
for large $s$. Here linear prediction is just orthogonal projection in covariance norm.

Work first in a finite free cube containing the supports and the shell. Cut every bond between $B_{s/2}$ and its complement. Restore first only those crossing bonds with neither endpoint in $S_s$. They have length at least $\epsilon_s s$. Their total coupling, including $\beta$, is at most $C_\sigma s^2(\epsilon_s s)^{-\sigma}$. The raw cross covariance between $f_s$ and $g_s$ starts at zero. Its derivative in a restored bond coupling $K_{uv}$ is at most
$$
 G_{\mathcal D}(f_s,u)G_{\mathcal D}(g_s,v)+G_{\mathcal D}(f_s,v)G_{\mathcal D}(g_s,u)
$$
in the current graph $\mathcal D$ with pair matrix $G_{\mathcal D}$, by the zero-field fourth-cumulant sign. The entrywise sign follows from the zero-field switching identity [Huang (8)](https://hexagonmath.org/2612.01421v1). Each row is bounded by $C X_s$ by Griffiths and the bulk bound. After division by $s^2 X_s$ the cross covariance at this intermediate stage is at most
$$
 C_\sigma X_s(\epsilon_s s)^{-\sigma}
      = C_\sigma (X_s/s^\sigma)^{1/2}=o(1).
$$

Restore the remaining crossing bonds. Each has an endpoint $u$ on the observation set. The minimum unnormalized residual variance cannot increase. Indeed if $W$ is the optimal residual, its coefficient derivatives disappear by orthogonality. The derivative in $K_{uv}$ equals
$$
 2G_{\mathcal D}(W,u)G_{\mathcal D}(W,v)+\operatorname{cum}_4(W,W,s_u,s_v)\le0 .
$$
The first term vanishes by the choice of $u$. The second is the second derivative of $\operatorname{Cov}(s_u,s_v)$ at zero field in the signed field direction given by $W$, hence nonpositive by [Ding, Song and Sun, Corollary 1.3](https://arxiv.org/pdf/2107.09243v3#page=2). All these matrices are nonsingular on finite sets by full support.

At the intermediate stage use predictor zero. Both self-variances there are bounded by their full-graph values by Griffiths. Thus the final projection energy dominates twice the final cross covariance less $o(1)$ in normalized units. Take free volume to infinity at each fixed $s,\beta$. The shell is finite and its limiting Gram matrix is positive definite by finite energy, since $\sum_x J(x)<\infty$. This proves (6) by (5).

## 3. A large one-dimensional spectral integral

Set $T_s=[-\pi s,\pi s]^2$, $w_s(q)=\widehat G_\beta(q/s)/X_s$ on $T_s$. Put $M=2^{1024}$, $T=2^N$ and consider only $s>T$. Define
$$
 H_s(t)=w_s(t,t)\qquad (M\le t\le\pi s).
$$
Extend $H_s$ constantly to $0\le t\le M$ and as $H_s(\pi s)(\pi s/t)^4$ beyond $\pi s$. It is decreasing and $t^4H_s(t)$ is increasing by the coordinate comparisons in §1. Also $w_s(q)\ge H_s(|q|)$ on $T_s$. We prove
$$
 I_s=\int_{-T}^T H_s(|t|)\,\frac{dt}{2\pi}\ \ge\ 35.             \tag{7}
$$
The very large fixed $M$ will make a multiplication error small in §5. No limits in $M$ or $T$ are taken.

For $1027\le j\le N$, put $m=s/2^j$ and $t=2^{j-3}=s/(8m)$. Use the following version of the shifted kernel in [Narwhal, Lemma 5](https://hexagonmath.org/2612.01832v1). On the lattice let
$$
 W(x)=\prod_{i=1}^2(1-|x_i|/m)_+.
$$
This is the autocorrelation of the indicator of $\{1,\ldots,m\}^2$ divided by $m^2$. Thus $\widehat W\ge0$ has integral one under normalized Haar measure. Its spatial mass is $m^2$. Multiply its transform by $\prod_{i=1}^2(1-\cos(16m k_i))$ in ordinary frequency $k\in[-\pi,\pi]^2$ and pair against $\widehat G_\beta$. The central contribution is at least
$$
 0.999\sum_{B_m} WG\ge 0.999\,m^2 X_m/(2m+1)^2\ge 0.249 X_m
$$
for large $s$, by the same product-measure comparison as in §2. Here $m\ge s/T\to\infty$. Only four translates have negative signs, each with coefficient $-1/2$. They are supported at distance at least $15m$ from zero. By (2) each pair there is at most $X_{16m}/(450m^2)$, using the $\ell^1$ ball of radius $15m$. Thus their combined cost is at most $X_{16m}/225$.

For the frequency upper bound use §1 off the coordinate axes:
$$
 \widehat G_\beta(k)\le X_s H_s(t)\prod_i\max(1,(8m k_i)^{-2}).
$$
Each cosine difference absorbs one factor at cost at most two. Therefore $0.249 X_m\le4 X_s H_s(t)+X_{16m}/225$. With $Z_j=2^j X_{s/2^j}/X_s$ and $Q_i=2^i H_s(2^i)$,
$$
 Z_j\le130 Q_{j-3}+0.3 Z_{j-4}\qquad(1027\le j\le N).           \tag{8}
$$

Sum the iterated inequality for $4096\le j\le N$. The initial remainder for each $j$ is at most $2^{1026}(0.3)^{768}$ by $Z_i\le2^i$, hence their sum is less than one. Each $Q_i$ gets total coefficient at most $130/0.7$ by the geometric series. On the other hand by (4),
$$
 \sum_{j=4096}^N Z_j\ge\int_{4096}^N2^{-\delta t}\,dt
   =\frac{32768}{\log 2}(2^{-1/8}-2^{-8})>42000.
$$
It follows that $\sum_{i=1024}^N Q_i>226$. Integrating on each $[2^{i-1},2^i]$ gives $I_s\ge \sum Q_i/(2\pi)$ and proves (7).

## 4. A test agreeing on the boundary

Use the Fourier convention $\widehat u(q)=\int e^{-iq\cdot x}u(x)\,dx$, with $dq/(2\pi)^d$ for all frequency norms on $\mathbb R^d$. Set $\lambda(q)=H_s(|q|)$ and introduce the signed measure
$$
 \nu_s=s^{-2}\sum_x b_s(x)\delta_{x/s}.
$$
By lattice inversion,
$$
 \int_{T_s}w_s(q)|\widehat\nu_s(q)|^2\,\frac{dq}{(2\pi)^2}
     =[b_s,b_s]=E_s .
$$
The Fourier transform of $\nu_s$ is $2\pi s$-periodic in both variables. On a translated square $T_s+2\pi s n$, $n\ne0$, its weight $\lambda$ is at most $(2|n|-1)^{-4}$ times the weight at the corresponding original point. There are $8k$ translates with $|n|=k$. Hence
$$
 \|\sqrt{\lambda}\,\widehat\nu_s\|_{L^2(T_s)}\le\sqrt{E_s},
 \qquad\|\sqrt{\lambda}\,\widehat\nu_s\|_{L^2(\mathbb R^2)}\le C.    \tag{9}
$$
Also $H_s(M)\ge\pi I_s/T$ and the monotonicity of $t^4H_s(t)$ give
$$
 1/\lambda(q)\le C_T(1+|q|)^4 .                                 \tag{10}
$$
The constant here can be enormous, but it is independent of $s$.

Define the continuous covariance row
$$
 K_s(z)=X_s^{-1}\sum_{a\in B_{3s}}G_\beta(a)F(z-a/s),
 \qquad Y=X_{3s/2}/X_s\le\min(D,2.25).
$$
Then $E_s=\int K_s\,d\nu_s$, since $S_s\subset B_s$ for large $s$. Moreover $|K_s|\le Y$ everywhere, even at noninteger $s z$, by the centered row bound of §2 on at most $3s+1$ consecutive integers per coordinate. The compactly supported functions $K_s$ have derivatives through order six bounded uniformly.

Set
$$
 U(t)=I_s^{-1}\int_{-T}^T e^{itu}H_s(|u|)\,\frac{du}{2\pi},
 \quad \varphi(t)=\psi(128t),\quad
 P(t)=\sum_{\pm}\varphi(t\pm1/2)U(t\pm1/2).
$$
The two bumps have disjoint supports. Evenness gives $P(\pm1/2)=1$ and $P'(\pm1/2)=0$. Every fixed-order derivative of $U$ is bounded independently of $s$ by the corresponding power of $T$. Put $\chi(z)=C_{0.505,0.51}(z_1)C_{0.505,0.51}(z_2)$. Our test is
$$
 A_s(z)=K_s(z)\chi(z)\big[P(z_1)+P(z_2)-P(z_1)P(z_2)\big].
$$
The difference $K_s\chi-A_s$ and its first derivatives vanish on all four lines containing the sides of the square of radius $1/2$.

We may replace $K_s$ by $A_s$ in its pairing with $\nu_s$ with error $o(1)$. Indeed $\chi=1$ on the support of $\nu_s$ eventually. Multiply $K_s\chi-A_s$ by a smooth cutoff equal to one on that support and supported within strips of width $2d_s$ about the lines, where $d_s=\epsilon_s+1/s$. One may use one minus the product of the four complementary one-dimensional cutoffs. The derivatives of order $k\le2$ of the cutoff are bounded by $C d_s^{-k}$. Those of the difference on the strips are bounded by $C_T d_s^{2-k}$ by Taylor's formula about the nearest line. Thus the product and its derivatives through order two have $L^2$ norms $O_T(\sqrt{d_s})$. Apply Fourier inversion, (9), (10) and Plancherel, with $T$ fixed.

Moreover $\widehat A_s/\sqrt{\lambda}$ has $L^2$ norm $o(1)$ off $T_s$ by (10), compact support and uniform bounds (depending on $T$) on the first six derivatives. Thus Cauchy–Schwarz and (9) give
$$
 E_s\le\sqrt{E_s}\|\widehat A_s/\sqrt{\lambda}\|_2+o(1).          \tag{11}
$$

## 5. The small norm of the test

We prove
$$
 \|\widehat A_s/\sqrt{\lambda}\|_2\le 2.2\,Y I_s^{-1/2}.          \tag{12}
$$
In each of the eight terms of $A_s$, let $A$ be $K_s\chi$ times its one or two shifted $\varphi$ factors. In particular $|A|\le Y$ and
$$
 |\widehat A(q)|\le 2^{300}(1+|q|)^{-6}.
$$
Indeed the polynomial in $\psi$ has degree 16 and sum of absolute coefficients $2^8$. Its integral over $[-1,1]$ is greater than $1/8$ by considering $[-1/4,1/4]$. All the rescalings use slopes at most $2^9$, so the derivatives through order six of each one-dimensional cutoff are bounded by $2^{90}$, including the zero extension. For $K_s$ the corresponding bound is $2^{94}$ by $X_{3s}\le9 X_s$. The product rule bounds the pure derivatives of $A$ through order six by $2^{284}$ since at most three factors vary along either coordinate. The support has area less than two. Integrating by parts six times in a largest frequency coordinate gives the stated Fourier bound.

Let $B$ be the remaining product of one or two shifted $U$ factors in the term. In frequency space write $R(q)=1/\sqrt{\lambda(q)}$. For one factor $\widehat B$ is supported on one axis, with the point mass there normalized for inversion. For two factors it is an ordinary density. By construction
$$
 \|\widehat U/\sqrt{H_s}\|_2^2=1/I_s,\qquad
 \|\widehat U\|_2^2\le H_s(M)/I_s\le\pi/M
$$
with $H_s$ evaluated at absolute values. In particular $R\widehat B$ has $L^2$ norm $I_s^{-1/2}$ in its own dimension for one factor. For two factors that norm is at most $\sqrt{2\pi/(M I_s)}$, since $R(u,v)^2\le H_s(|u|)^{-1}+H_s(|v|)^{-1}$. Phases from the shifts do not change these estimates.

For each term replace $R\widehat{AB}$ by $\widehat A*(R\widehat B)$, with the convolution using the normalized frequency measure in the dimension of $B$. The cost in two-dimensional $L^2$ is at most $2^{-20} I_s^{-1/2}$. Indeed the flat extension to $M$, monotonicity and fourth-power control give
$$
 |R(q)-R(k)|\le R(k)\big[(1+|q-k|/M)^2-1\big].
$$
For $|q|\ge|k|$ use $R(q)/R(k)\le(\max(M,|q|)/\max(M,|k|))^2$. The reverse case follows by interchanging and using monotonicity. Hence the error is bounded by the convolution of $|R\widehat B|$ with $2^{302}M^{-1}(1+|q|)^{-4}$. The latter kernel has two-dimensional $L^1$ norm at most $2^{304}/M$. At fixed other frequency $v$ its one-dimensional $L^1$ norm is at most $(2^{304}/M)(1+|v|)^{-3}$, by splitting at $|v|$. Apply Young's inequality in two dimensions or apply it in one dimension and then integrate the squared estimate in $v$. With $M=2^{1024}$ both errors meet the stated bound.

By inversion the replacement is a product in physical space. For the four terms with two factors each such product has $L^2$ norm at most $Y\sqrt{2\pi/(M I_s)}$ by Plancherel. For a single factor it takes the form
$$
 A(z)V(z_i\pm1/2),\qquad \widehat V(u)=\widehat U(u)/\sqrt{H_s(|u|)}.
$$
Its squared norm is at most $1.02 Y^2/I_s$, by the length of the support of $\chi$ in the other coordinate. Parallel strips are disjoint. At a crossing of perpendicular strips we can bound the squared sum by twice the sum of squares. For each of the four terms, the part where this extra copy is needed has transverse length at most $4/128$. Thus their sum has squared norm at most $4(1.02+4/128)Y^2/I_s$. Combining all these bounds and $Y\ge1$ proves (12).

Finally $Y^2/(D-1)\le4.05$ by $Y\le\min(D,2.25)$ and $1.99\le D\le4$. From (6), (7), (11) and (12) we obtain
$$
 \tfrac34\le \frac{E_s}{D-1}
 \le \frac{(2.2)^2\,4.05}{35}+o(1)<0.57
$$
for large $s$, a contradiction. This excludes (4) and proves (1).

The very large fixed scales in the proof enter only analytic estimates. No enumeration or numerical approximation at those scales is required. The result gives no decision between the proposed exponents in the disputed window $7/4<\sigma<2$.
