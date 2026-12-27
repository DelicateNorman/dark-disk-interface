# How wide a dark disk per unit interface?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers. A new problem and partial results for review.

## 1. Two competing patterns

Consider the diffraction of a periodic two-phase film. Remove the forward peak and look for the largest disk around the origin with no peaks in its interior. We ask how large its radius can be at a fixed cost in phase boundary per unit area.

Two simple constructions are layers and a triangular array of round inclusions. They give the same answer at the area fraction
$$
 f_*=\frac{2}{\pi\sqrt3}=0.3675525969\ldots .
$$
Can a more complicated cell improve strictly on both?

**What we can show.** Write $K$ for the first nonzero wavenumber actually present, and $s$ for the length of interface per unit area. At this fraction we obtain
$$
 \pi\ \le\ \sup K/s\ \le\ \frac{\pi}{4 f_*(1-f_*)}
 =3.3786715288\ldots .
$$
We ask if the left value is exact. The upper estimate comes from a signed average of translation mismatches and is sharp at half filling. At the fraction $f_*$ the proposed inequality holds if the shortest reciprocal shell is visible, or for any pattern depending on just one coordinate.

We also give a local result for the disk array, uniform in the size and shape of a commensurate supercell. Finally, we give a finite test for strict counterexamples and prove sufficiency of this certificate format in principle: a violation, if one exists, admits such a witness. This last step deals with exact extinctions, not a tolerance on diffraction intensities.

\newpage

## 2. Formulation

Let $\Lambda\subset\mathbb R^2$ be any rank-two lattice, $A$ its cell area, and
$$
 \Lambda^*=\{q:q\cdot v\in2\pi\mathbb Z\text{ for all }v\in\Lambda\}.
$$
On the flat torus $T=\mathbb R^2/\Lambda$ take a measurable set $E$ of finite perimeter $P$ and area $fA$, $0<f<1$. Thus for $u=\mathbf1_E$, $P=|Du|(T)$ is its total variation, counting an ordinary smooth interface once. Put
$$
 \widehat u(q)=\frac1A\int_T u(x)e^{-i q\cdot x}\,dx,\quad
 s=P/A,\quad K=\min\{|q|:q\in\Lambda^*,\ q\ne0,\ \widehat u(q)\ne0\}.
$$
Both $s$ and $K$ are strictly positive and finite. Extinctions are exact; a small nonzero coefficient still counts. There is no primitive-cell requirement. Passing to a larger period cell leaves these observables unchanged by character orthogonality.

**Question.** If $f=f_*$, is $K\le\pi s$ always true? Prove it or give a rigorous strict counterexample. Neither the lattice nor the number of components is fixed.

**Physical interpretation.** In kinematic diffraction the nonforward intensities are proportional to $|\widehat u(q)|^2$ for a fixed nonzero phase contrast. For equal diffusivity $D>0$ in both phases, start with concentration $u$. Its excess overlap with the initial phase is
$$
 \frac1A\int_T (u-f)e^{Dt\Delta}(u-f)\,dx
 =\sum_{q\ne0}|\widehat u(q)|^2 e^{-D|q|^2t}.
$$
Its exponential decay rate is exactly $D K^2$: bound the sum below by the first occupied shell and above by $f(1-f)e^{-DK^2t}$. This connects the question to diffusion spreadability [1]. We make no assertion of exact optical transparency under multiple scattering.

\newpage

## 3. Calibration and positive examples

Layers of period $L$ with occupied width $fL$ give $s=2/L$, $K=2\pi/L$ (the fundamental has magnitude $\sin(\pi f)/\pi$), hence $K/s=\pi$.

More generally, take finitely many intervals per period, with $2m$ jumps after removing redundant endpoints. The first occupied positive harmonic has index at most $m$. Indeed, in angular units with jumps at $a_j$ the real trigonometric polynomial
$$
 \prod_{j=1}^{2m}\sin((x-a_j)/2)
$$
has degree at most $m$ and after a sign choice agrees in sign with $u-f$ between jumps. Its integral against $u-f$ cannot vanish. Thus $K/s\le\pi$ for arbitrary parallel layers, including extinctions. One-dimensional periodic indicators of finite variation have this form up to null sets.

For the triangular lattice $L_0$ of nearest spacing one, $A_0=\sqrt3/2$ and the shortest reciprocal length is
$$
 K_0=4\pi/\sqrt3.
$$
A disk of radius $a=1/\pi$ at each lattice point gives $f=f_*$, $P=2$ per primitive cell and $K_0/s=\pi$. The first shell is present. Indeed the disk transform divided by its area is $2J_1(x)/x$ at $x=a|q|$, by angular integration and the Bessel series. At $x=4/\sqrt3$ this is at least $1-x^2/8=1/3$ by the alternating series.

Varying the radius near this choice leaves the first shell visible and gives $s/K=\sqrt{\sqrt3 f/(2\pi)}$; hence the crossing with layers. Here and below $J_j$ is the Bessel function of the first kind.

\newpage

## 4. Why the first occupied shell matters

Let $l$ be the shortest nonzero period of the chosen lattice. Rotation by a right angle and multiplication by $2\pi/A$ takes the lattice to its reciprocal, by the dual basis formula. In particular the shortest reciprocal length is $2\pi l/A$. Also $A\ge\sqrt3\,l^2/2$: extend a shortest vector (necessarily primitive) to a basis and reduce the other vector along it to have parallel component at most $l/2$ in absolute value.

We recall the elementary isoperimetric bound on a flat two-torus:
$$
 P\ \ge\ \min\{2l,\,2\sqrt{\pi A\min(f,1-f)}\}.
$$
For smooth boundaries, if a component has nonzero homology its lifted displacement is a lattice vector of length at least $l$. The other displacements must sum to the opposite vector. If all are contractible, each bounds a disk lifting isometrically in the intrinsic metric to a planar region. To see this, its lifted Jordan curve and its translates are disjoint; nesting of distinct translates is impossible by equal area. Maximal such disks have disjoint interiors, and the exterior of their union is connected. They therefore cover one of the phases up to null sets. Sum their Euclidean perimeter bounds and use $\sum\sqrt{x_j}\ge\sqrt{\sum x_j}$. Approximation in volume and perimeter as in §15 gives the general case.

At $f=f_*$ this implies $P\ge2l$. Thus if **any** shortest reciprocal vector is visible,
$$
 K/s=2\pi l/P\le\pi .
$$
For a violation the entire shortest shell must go dark, even if we work with the full period lattice. Applying the same isoperimetric argument to a large repeated cell alone would give a lower bound on $P$ growing only like its linear size.

\newpage

## 5. The signed translation bound

We now prove for every $0<f<1$ and all periodic patterns as in §2 that
$$
 \pi s/K\ge4 f(1-f). \tag{1}
$$
Scale to $K=1$. Extend the pattern constantly in a third coordinate. Let $e$ be a uniformly distributed direction on the unit sphere in three dimensions, and average the fraction of points where translation by $re$ changes the phase:
$$
 M(r)=\mathbb E_e\,\frac1A\int_T
 |u(x+r e_{\parallel})-u(x)|\,dx,\qquad r\ge0 ,
$$
where the subscript denotes planar projection.

This function is subadditive by the triangle inequality and translation invariance. Moreover $M(r)\le sr/2$. For smooth functions integrate the directional derivative along the segment and use $\mathbb E|e\cdot v|=|v|/2$. Convolving the indicator with smooth approximate identities proves the same bound since convolution does not increase total variation and the translates converge in $L^1$.

It follows that
$$
 G(r)=sr/2-M(r)
$$
is nonnegative and **nondecreasing**, since $M(r+h)-M(r)\le M(h)\le sh/2$. This stronger property lets us use weights of both signs.

For a binary indicator the absolute difference is the squared difference. By Parseval and the uniform distribution of a coordinate of $e$ on $[-1,1]$,
$$
 M(r)=2\sum_{q\ne0}|\widehat u(q)|^2
 \left(1-\frac{\sin(|q|r)}{|q|r}\right).
$$
The sum of the weights $|\widehat u(q)|^2$ over $q\ne0$ is $f(1-f)$.

\newpage

## 6. A multiplier vanishing at the odd shells

Take $w(r)=-r\cos r/2$ for $0\le r\le\pi$. Then
$$
 \int w=1,\qquad \int rw=\pi,\qquad
 \int wG\ge G(\pi/2)\int w\ge0
$$
with integrals on that interval. The inequality follows from the single change of sign, negative to positive, and the monotonicity in §5. Direct integration gives
$$
 \int_0^\pi w(r)\frac{\sin(kr)}{kr}\,dr
 =\frac{1+\cos(\pi k)}{2(1-k^2)} .
$$
The continuous value at $k=1$ is zero. For $k\ge1$ this transform is nonpositive, vanishing at every positive odd integer. Thus absolute convergence and §5 give
$$
 2 f(1-f)\ \le\ \int_0^\pi w(r) M(r)\,dr
 \ \le\ \frac{\pi s}{2}.
$$
Restoring the scale proves (1). At $f=1/2$ layers attain it. At $f=f_*$ the relative lower bound on the perimeter for a fixed gap is $0.92983074\ldots$ times the layer cost.

For layers with an unequal split the second harmonic is present, so there is slack in the multiplier step. For round disks even the directional translation estimate has a deficit: on short chords a small translation can cross twice. The two competitors are not explained by saturation of the same steps in (1).

The next argument uses the low-frequency constraints individually. It addresses deformations of arbitrarily many circles without a lower bound on the spacing of the *supercell* frequencies.

\newpage

## 7. Local result for the triangular disk array

Fix any finite-index sublattice $\Lambda$ of $L_0$ and let $N=[L_0:\Lambda]$. In the supercell put one star-shaped region about each $j\in L_0/\Lambda$, with radial boundary
$$
 j+a(1+h_j(\theta))n(\theta),\qquad
 n=(\cos\theta,\sin\theta),\quad a=1/\pi .
$$
Allow a common translation of the reference centers. Take real $C^1$ periodic graphs with
$$
 |h_j|,\ |h'_j|\le\epsilon=10^{-5},\qquad
 \mathbb E_j\langle h_j n\rangle=0 ,
$$
where brackets average over angle and $\mathbb E_j$ averages over the centers. The last condition fixes the common translation. Disjointness follows from the radii bound.

**Claim.** At $f=f_*$, if $K\ge K_0$, then $K=K_0$ and
$$
 P/(2N)\ \ge\ 1+10^{-4}\,\mathbb E_j\langle h_j^2\rangle . \tag{2}
$$
This uses the same neighborhood for all supercells in the stated coordinates. The first shell of $L_0$ stays visible: relative to the original disk area per site, its amplitude starts at least $1/3$ and changes by at most $2\epsilon+\epsilon^2$ by symmetric difference.

The condition on the first harmonics is a choice of origin locally. For any fixed supercell, a small translation $a d$ of the reference centers changes the radial graphs at the original disks to first order by $-d\cdot n$. The derivative of the centering equation in $d$ is $-I/2$. The implicit function theorem applies near the disks (the rays meet the curves transversally, so their intersection radii are differentiable in the shift). We state the numerical radius after centering.

\newpage

## 8. Exact constraints with controlled remainders

Use the normalized discrete Fourier transform
$$
 H_q(\theta)=\mathbb E_j\,e^{-iq\cdot j}h_j(\theta),
 \qquad q\in\Lambda^*/L_0^* ,
$$
where one representative is chosen for each character. Thus $\sum_q\langle|H_q|^2\rangle=W^2:=\mathbb E_j\langle h_j^2\rangle$. Write $c=aK_0=4/\sqrt3$.

For each nonzero character choose a closed equilateral triangle of $L_0^*$ of side $K_0$ containing $q$, with vertices $v_i$, $i=1,2,3$. Put $p_i=(q-v_i)/K_0$. With the barycentric weights $\alpha_i$ of $q$ we have
$$
 0<|p_i|<1,\quad \sum_i\alpha_i p_i=0,\quad
 \sum_i\alpha_i|p_i|^2=\sum_{i<j}\alpha_i\alpha_j\le1/3 .
$$
The strict distances hold even on an edge away from the vertices. All three modes $q-v_i$ must vanish. Subtract the unperturbed disk integrals and divide by the common area factor $2\pi a^2 N$. This gives
$$
 \langle H_q e^{-i c p_i\cdot n}\rangle + E_{qi}=0 . \tag{3}
$$
In fact with $d_i=c p_i\cdot n$ the integrand before taking the linear part is the transform in $j$ of
$$
 e^{-i d_i}\int_0^{h_j}(1+y)e^{-i d_i y}\,dy .
$$
For $q=0$ take all $p_i=0$ and use the fixed area in place of the three modes, so (3) still holds. The zero character has no first angular harmonic by centering.

\newpage

## 9. Why the remainder is uniform

For each $i$,
$$
 \left(\sum_q |E_{qi}|^2\right)^{1/2}\le 2\epsilon W . \tag{4}
$$
A bound on the error for one mode multiplied by the square root of the number of modes would not suffice. Instead expand $(1+y)e^{-id_i y}$ in powers of $y$. For $k\ge1$ the modulus of the coefficient of $y^k$ is bounded by
$$
 B_k=c^k/k!+c^{k-1}/(k-1)! .
$$
After integrating, each resulting term is the angular average of the transform of $h_j^{k+1}$ times a multiplier bounded by $B_k/(k+1)$, depending on $q$ and $\theta$ but **independent of $j$**. Angular Cauchy–Schwarz and discrete Parseval bound its $\ell^2$ norm by
$$
 \frac{B_k}{k+1}(\mathbb E_j\langle |h_j|^{2k+2}\rangle)^{1/2}
 \le \frac{B_k}{k+1}\epsilon^k W .
$$
Summing gives at most $\epsilon(1+c)e^{c\epsilon} W/2<2\epsilon W$.

We will use three types of angular data. In the orthonormal basis $e^{im\theta}$ let $M_q$ be the modulus of the constant coefficient of $H_q$, $T_q$ the norm of its projection onto the first harmonics, and
$$
 S_q^2=\sum_{|m|\ge2}(m^2-1)|H_{q,m}|^2 .
$$
Write $M,T,S$ for their $\ell^2$ norms over $q$. The high-harmonic part thus has norm at most $S/\sqrt3$. For $D^2=\mathbb E_j\langle|h'_j|^2\rangle$ we have $D^2-W^2=S^2-M^2$. We need to control variations of disk areas, not just translations.

\newpage

## 10. Bessel estimates

For $0\le x\le c$ put $F(x)=2J_1(x)/x$ with $F(0)=1$. We use
$$
 1/3\le F(x),\quad J_0(x)\le F(x),\qquad
 \frac{J_0(x)-x^2/8}{F(x)}\ge 1-x^2/2 . \tag{5}
$$
Set $z=x^2/4\le4/3$. The alternating series gives $F\ge1-z/2$, $F\le1$ and $F-J_0=J_2\ge0$. Lower approximations for $J_0,F$ are respectively
$$
 j=1-z+z^2/4-z^3/36,\qquad
 h=1-z/2+z^2/12-z^3/144 .
$$
For $z\le1/2$ bound $J_0+(2z-1)F-z/2$ below by $j+2z-1-z/2=z(18+9z-z^2)/36$. Otherwise use
$$
 j+(2z-1)h-z/2=z(144-120z+21z^2-2z^3)/144\ge0 ,
$$
since the cubic decreases and is positive at $4/3$.

In (3) the contribution of $|m|\ge2$ is bounded by
$$
 S_q\left(2\sum_{m=2}^\infty\frac{J_m(x)^2}{m^2-1}\right)^{1/2}
 \le S_q\,x^2/8,\qquad x=c|p_i|. \tag{6}
$$
Indeed the angular Fourier coefficients of the plane wave have moduli $|J_m(x)|$, by expanding the exponential. The series for $m\ge2$ gives $|J_m(x)|\le (x/2)^m/m!$. The first bound at $m=2$ is $x^2/8$, and successive squared bounds have ratio at most $4/27$. Use $(2/3)/(1-4/27)<1$.

\newpage

## 11. Eliminating translation from the moment constraints

For a nonzero character combine equations (3) with nonnegative multipliers $\alpha_i/F(x_i)$, $x_i=c|p_i|$. In the orthonormal basis $\sqrt2\cos\theta,\sqrt2\sin\theta$ the row of first-harmonic coefficients in (3) is
$$
 -i\frac{c}{\sqrt2} F(x_i)\,p_i^{\mathsf T}.
$$
Their weighted sum vanishes by §8. For the remaining coefficients put
$$
 C=\sum_i\alpha_i\frac{J_0(x_i)}{F(x_i)},\qquad
 B=\sum_i\alpha_i\frac{x_i^2}{8F(x_i)} .
$$
By (5) and the barycentric variance bound,
$$
 C\le1,\qquad C-B\ge1-c^2/6=1/9.
$$
Thus $1/C\le9$ and $B/C\le8/9$. The triangle inequality and (6) now give
$$
 M_q\le (8/9)S_q+27\left(\sum_i |E_{qi}|^2\right)^{1/2},
$$
since $1/F\le3$ and the $\alpha_i$ sum to one. This holds for $q=0$ directly from the area equation. Using (4),
$$
 M\le(8/9)S+99\epsilon W . \tag{7}
$$

The first term on the right has coefficient strictly below one. The second term still involves the full deformation, including first harmonics which have zero quadratic cost in $D^2-W^2$. To absorb this term we use two of the constraints again, without taking their barycentric combination.

\newpage

## 12. Completing the local estimate

Discard the row of largest barycentric weight for $q\ne0$. The remaining two $p_i$ form a row matrix with absolute determinant at least $\sqrt3/6$ by the area formula for the discarded weight. Its operator norm is at most $\sqrt2$. After row scaling by $cF(x_i)/\sqrt2$ its smaller singular value is therefore greater than $1/10$. Equation (3), angular Cauchy–Schwarz on each of the two remaining rows and (4) yield
$$
 T\le 10\left(\sqrt2(M+S/\sqrt3)+2\sqrt3\epsilon W\right).
$$
There is no zero-character contribution to $T$. Consequently
$$
 W\le16(M+S/\sqrt3)+35\epsilon W .
$$
Together with (7) and $\epsilon=10^{-5}$ this gives $W\le25S$, $M\le0.92 S$. In particular
$$
 D^2-W^2\ge0.15 S^2\ge0.15 W^2/625.
$$

The exact area identity is $2\mathbb E_j\langle h_j\rangle=-W^2$. Rationalizing the difference between the arclength integrand and $1+h_j$,
$$
 \frac P{2N}=\mathbb E_j\left\langle\sqrt{(1+h_j)^2+(h'_j)^2}\right\rangle
 \ge 1-\frac{W^2}2+\frac{D^2}{2(1+2\epsilon)}
 \ge 1+10^{-4}W^2 .
$$
This proves (2). We have held the periods fixed within each comparison and required the whole original open gap to remain empty. This is not a theorem about arbitrary nearby lattices, topological changes, or a possible tradeoff involving a smaller $K$.

\newpage

## 13. Certifying a violation by finitely many inequalities

Here is a sufficient test, implemented in verify.py. Use fractional coordinates $y$ in the unit square, with physical position $By$ for a positive-determinant basis matrix $B$. Choose a rational cutoff $k>0$ unequal to every reciprocal length and list one index from each opposite pair
$$
 0<2\pi|B^{-\mathsf T}m|<k,\quad m\in\mathbb Z^2 .
$$
Form a real vector $F(y)$ from 1 and the cosines and sines of $2\pi m\cdot y$ for this list. Start with a triangulated polygonal phase $U$ and residual
$$
 r=\int_U F(y)\,dy-(f_*,0,\ldots,0)^{\mathsf T}.
$$
Choose $b$ disjoint closed disks of common radius $\rho$ in the open square, each in one phase up to null sets and clear of the interface. At center $y_j$ assign sign $\sigma_j=-1$ for removal from $U$, $+1$ for addition. Define
$$
 V_j=\sigma_j F(y_j),\quad V=[V_1\ \cdots\ V_b],\qquad
 R=V^{\mathsf T}(VV^{\mathsf T})^{-1}.
$$
Require full row rank. For a trial vector $t$ put $X=t-R(r+Vt)$, so $r+VX=0$. Choose slack $\delta>0$, and require
$$
 \begin{aligned}
 \delta\sum_l|R_{jl}|&<\min(X_j,\pi\rho^2-X_j)\quad\text{for each }j,\\
 b\pi\rho^2\, 2\pi|m|\rho&<\delta\quad\text{for each listed }m .
 \end{aligned} \tag{8}
$$
The second check is vacuous for an empty list. These are open conditions. A geometric test for the strict improvement follows on the next page.

\newpage

## 14. Why the test is sound

For $\|z\|_\infty\le\delta$ make circular changes of fractional areas $a_j=(X+Rz)_j$ at the chosen centers with the prescribed signs. By (8) they fit. In the linear point-mass model the residual becomes $z$. For the true disks it is $z+e(z)$, where $e$ is continuous, the constant component is zero and the other components satisfy $|e_l|<\delta$ by the Lipschitz constants in (8). Brouwer's fixed point theorem applied to $-e$ gives exact cancellation, including the area.

Let $P_0$ bound the physical perimeter of $U$. Under $B$, each small circle contributes at most $2\pi\rho\|B\|_F$, using the Frobenius norm. The final $K/s$ is thus at least
$$
 \frac{k\det B}{P_0+2\pi b\rho\|B\|_F} . \tag{9}
$$
If this exceeds $\pi$ the problem has a negative answer.

**Implementation.** The checker sums the lengths of oriented triangle edges after cancelling matching reversed edges modulo the periods. Unmatched subdivisions can only increase this perimeter bound. It integrates the positive exponential on the triangles by the divergence theorem. With $d=q-p$, a surviving boundary edge from $p$ to $q$ contributes
$$
 \frac{\det(m,d)}{2\pi i\,|m|^2}
 e^{\pi i m\cdot(p+q)}
 \frac{\sin(\pi m\cdot d)}{\pi m\cdot d},
$$
with the continuous value for the last factor. The opposite Fourier convention just conjugates each moment. The index search is exhaustive since $|m|<k\|B\|_F/(2\pi)$. Rational geometry and ball enclosures suffice; inconclusive comparisons must not certify a violation.

\newpage

## 15. From finite perimeter to rational geometry

We show next that if any strict violation exists, one can satisfy the preceding test with rational input. The test does not assume regularity of a hypothetical violating set.

First, on any fixed flat torus an indicator of finite perimeter admits polygonal approximations converging in measure with perimeter converging to the given perimeter. Here are the details needed for this application. Smooth by periodic positive mollification. The $L^1$ error tends to zero and the gradient integral is at most the original perimeter by convolution of measures. For thresholds in $[\eta,1-\eta]$ the error in measure of the superlevel set is at most the $L^1$ error divided by $\eta$. The coarea formula and Sard's theorem give a regular level in this interval of perimeter at most
$$
 P/(1-2\eta)+\eta .
$$
Take $\eta\downarrow0$ slowly enough. Lower semicontinuity gives convergence of the perimeters.

Each regular boundary is a compact smooth one-manifold, with finitely many embedded loops. Polygonal interpolation on fine partitions approximates their lengths and enclosed phases: in disjoint tubular neighborhoods the approximants project one-to-one onto their curves for sufficiently fine partitions, by uniform tangent continuity. The vertices can be perturbed to rational **fractional** coordinates with arbitrarily small further error, preserving embeddings and using periodic copies at the seams. One can take transverse crossings of the square edges avoiding its corners. Cutting the resulting polygonal pattern along the square and triangulating with matching subdivisions on opposite sides gives the required rational triangles. Additional rational polygonal cuts can be included in the same subdivision. These operations can also be done by taking the planar arrangement of all supporting lines in the square and triangulating the selected convex faces.

For the standard variation and approximation background see [5]. This approximation by itself does **not** preserve any extinction. The next two sections supply exact corrections.

\newpage

## 16. Finding places to correct all the moments

Suppose $E$ violates $K\le\pi s$. Choose a rational $k$ strictly between $\pi s$ and $K$, avoiding reciprocal lengths. Replace the physical basis by a sufficiently close rational one keeping the same fractional set. The list of modes below $k$ stays fixed by discreteness and the uniform finite search bound of §14. Their moments and the fractional area are unchanged. The strict inequality $k>\pi s$ persists, since small linear distortions change perimeter and area by factors tending to one (use §15 and lower semicontinuity for the perimeter upper bound).

Write $E'$ for the fractional set and $u'$ for its indicator. Consider all points of density one of either phase in the open square. Assign vectors $-F(y)$ in $E'$ and $+F(y)$ outside as in §13. Their convex hull has zero in its interior. Otherwise a nonzero linear functional separates them weakly from zero. Its trigonometric polynomial $g$ then has $g\le0$ almost everywhere on $E'$ and $g\ge0$ almost everywhere outside, by the density theorem. But
$$
 \int_{[0,1]^2}(u'-f_*)g=0
$$
by the exact constraints. This forces $g=0$ almost everywhere, contradicting linear independence of the constant and the distinct real Fourier pairs.

Only finitely many such points are needed: take small positive and negative coordinate vectors inside the hull and combine their finite representations. Use distinct points. Their signed column matrix $V_0$ has full row rank, and there is a strictly positive vector $w$ with $V_0w=0$. Indeed the negative of a small multiple of the sum of the columns belongs to their convex hull. Scale $w$ to have every entry strictly below $\pi$.

The density points need not have open phase neighborhoods. In particular we cannot insert a disk of a fixed size at each and assert the sign of the resulting change.

\newpage

## 17. Completing the finite witness argument

Take small rational $\rho\downarrow0$ and move the selected points by $o(\rho)$ to rational centers. Approximate $E'$ by the polygons of §15 with fractional area of symmetric difference $o(\rho^2)$ and physical perimeter error $o(1)$. Force the desired phase throughout each square of half-side $2\rho$ about a center. The squares are disjoint and inside the unit square eventually. These changes cost $o(\rho^2)$ in measure by the density property and at most $O(\rho)$ in additional perimeter, using the edges of the finitely many squares. Use conforming triangles, including matched cuts on opposite sides of the unit square. This gives $U$.

The reserve disks are now clear of the boundary. We have $r=o(\rho^2)$, $V\to V_0$, and $R$ bounded. Choose rational trial vectors $t=\rho^2(w+o(1))$. Then
$$
 X=\rho^2(w+o(1)).
$$
Choose positive rational $\delta$ asymptotic to $\rho^{5/2}$. The first condition of (8) holds since $0<w_j<\pi$; the second holds because its left side is $O(\rho^3)$. With matched subdivisions the checker counts the true polygonal perimeter: internal edges occur in opposite pairs and the torus seams are identified. Hence (9) is strictly greater than $\pi$ for sufficiently small $\rho$ by the original strict margin at cutoff $k$.

This proves the claim about finite rational witnesses. All strict comparisons can in principle be verified with sufficiently precise enclosures; there is no claimed resource bound, and the supplied implementation has ordinary machine limitations. The argument does not produce a finite stopping rule for a positive answer. In particular even a search yielding ratios close to $\pi$ from below would not prove optimality.

\newpage

## 18. Sources and scope

[1] S. Torquato, [Diffusion Spreadability as a Probe of the Microstructure of Complex Media Across Length Scales](https://arxiv.org/abs/2109.09272v1), especially Eqs. (73)–(75) and Table II. The long-time rate for periodic sphere packings involves the first Bragg peak. Section V.D asks about different convex decorations of a given configuration. Here the interface cost is explicit, the set need not be a particle decoration, and we optimize the exponential rate in units of $D s^2$.

[2] J. Kim and S. Torquato, [Extraordinary Optical and Transport Properties of Disordered Stealthy Hyperuniform Two-Phase Media](https://arxiv.org/abs/2401.08448v2), introduction and §2.1. They compare media using inverse specific surface as a length and discuss spectral density, transport and optical response.

[3] C. Vanoni, P. J. Steinhardt and S. Torquato, [Two-dimensional stealthy hyperuniform polycrystalline disk packings](https://arxiv.org/abs/2606.23628v2), especially Fig. 10 and Eq. (27). Their dimensionless wavenumber also uses specific surface. The optical cutoff in that calculation uses a strong-contrast approximation; our gap is defined directly by the phase indicator.

[4] S. Torquato, G. Zhang and F. H. Stillinger, [Ensemble Theory for Stealthy Hyperuniform Disordered Ground States](https://arxiv.org/abs/1503.06436v2), §VI, Table II and discussion of extinctions. A cutoff compared to point density does not impose our constraint on interface length for general shapes.

[5] F. Maggi, [Sets of Finite Perimeter and Geometric Variational Problems](https://doi.org/10.1017/CBO9781139108133), Cambridge University Press, 2012.

**Checks.** See the accompanying guide for symbolic checks, numerical comparisons, the certificate format and rejection tests. The local theorem and finite-witness argument require mathematical review. The included calibration file is not a counterexample.
