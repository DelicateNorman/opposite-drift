# 1 \quad Can a fast photon also resist opposite frequency drift?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)

*New question and partial results for review, 26 December 2026.*

A qubit hands its excitation to a cavity, which feeds an identical node downstream. A slow frequency fluctuation acts with opposite signs on the two qubits. The phase accumulated while waiting can cancel. Can one also minimize the phase error **during** the handoff simply by making the photon as short as possible?

We work at critical damping for the maximum allowed exchange coupling. We optimize both real couplings, including their signs, and the entire duration, without a small-detuning approximation in the objective. The input is an equal superposition and the phase reference is fixed.

## Question

Let $E_*(\sigma)$ be the optimal mean infidelity of §2, and $J_{\rm fast}$ the explicit response integral of §3. Prove or disprove
$$
             \lim_{\sigma\downarrow0} E_*(\sigma)/\sigma^2=J_{\rm fast}.
$$
The constant on the right, not a rounded decimal, is the target. The following are our partial results, subject to review.
$$
 \left(\sqrt{112/5}-1\right)^2
 \le \lim_{\sigma\downarrow0} E_*(\sigma)/\sigma^2
 =\min_f J(f)\le J_{\rm fast},\qquad
 29.4497955633<J_{\rm fast}<29.4497955635 .
$$
The minimum is over noise-free matched photons on the whole line. We prove its existence, give the constraints explicitly, and show that the proposed photon uniquely minimizes the **variance in time**, up to translation and overall sign. The response cost includes another term.

We also obtain the sharp leading error for independent drifts, and the crossover when a weak common drift spoils the cancellation. These are different optimization problems and provide checks on the physical scale.

\newpage

# 2 \quad Physical model and admissible policies

Use the energy decay rate of each cavity as frequency unit. There is one lossless, dispersionless, one-way Markov connection, zero delay in our clock, no other loss or drive, and no monitoring. Choose $H>0$ and two deterministic measurable functions $u,v:[-H,H]\to[-1/4,1/4]$. These choices may depend on $\sigma$, never on the realized offsets. Start at $(q,c,r,b)=(1,0,0,0)$ at $-H$. With a fixed choice of phases for the two cavity amplitudes the one-excitation equations are
$$
 \begin{aligned}
 \dot q&=-i\delta_1 q-u c,\qquad &\dot c&=u q-c/2,\\
 \dot r&=-i\delta_2 r+v b, &\dot b&=c-b/2-vr .
 \end{aligned} \tag{1}
$$
Here $q,r$ are the qubit amplitudes relative to vacuum. Our primary question uses a single standard real normal variable $X$,
$$
  \delta_1=\sigma X,\quad \delta_2=-\sigma X,\qquad
  E_*(\sigma)=\inf_{H,u,v}\mathbb E\,\frac{1-\Re r(H)}2.
$$
The signs model, for example, opposite linear sensitivities to one slow bias error. This is a specified idealization; no assertion of perfect anticorrelation in an experiment is needed.

**Why this observable?** The total squared amplitude in (1) decreases at rate $|c-b|^2$. Include the lost photon in the output field. For input $(|0\rangle+|1\rangle)/\sqrt2$ the receiving qubit's coherence has magnitude $|r|/2$, with phase set by $r$. Its fidelity to the same superposition is $(1+\Re r)/2$. In particular a pure phase error counts even at unit population transfer. Also,
$$
  2(1-\Re r(H))=|1-r(H)|^2+|q(H)|^2+|c(H)|^2+|b(H)|^2
                   +\int_{-H}^H |c-b|^2\,dt .
$$

The cap $1/4$ is the point at which the two characteristic roots of an isolated resonant node with constant maximum coupling coincide. No bound on slew rate or on the number of sign changes is imposed.

\newpage

# 3 \quad An explicit candidate

For $s\ge0$ set
$$
 a(s)=\sqrt{2/5}\,e^{-s/4},\qquad
 Q(s)=a(s)(1+s/8),\quad C(s)=a(s)(1/2+s/8).
$$
The photon and emission control on the full line are
$$
 f_0(t)=C(|t|),\qquad
 u_0(t)=
 \begin{cases}
   1/4,&t\ge0,\\
   [C(s)-Q(s)/4]/\sqrt{1-Q(s)^2-2C(s)^2},&t=-s<0.
 \end{cases}
$$
The physical receiving control is $u_0(-t)$. Define a real vector $z$ by
$$
 A(w)=\begin{pmatrix}0&-w\\ w&-1/2\end{pmatrix},\qquad
 z'=A(u_0)z+(0,f_0)^T,\qquad z(-\infty)=0 .
$$
Write $z_c$ for its second component. Then
$$
 J_{\rm fast}=\int_{\mathbb R}\!\left[t f_0(t)-
              \tfrac12\{z_c(t)-z_c(-t)\}\right]^2dt . \tag{2}
$$

![](pulse.png){width=100%}

The first term alone gives $112/5$. The cavity response increases the squared norm in this example. The control derives from the time-reversal construction in [1,2]. We are asking about its global robustness, not claiming the pulse as new. A finite implementation cuts off both ends and starts in the specified qubit state.

\newpage

# 4 \quad A representation by two emissions

For a control $w$ let $x=(x_q,x_c)^T$ solve
$$
 x'=(A(w)-i\delta P_q)x,\qquad x(-H)=e_q,\qquad
 P_q=e_q e_q^T,\quad e_q=(1,0)^T,\quad e_c=(0,1)^T .
$$
The emitted amplitude is $x_c$. Use controls $w_1=u$ and $w_2(t)=v(-t)$, each in its own forward clock; denote the two amplitudes by $F_j(t;\delta_j)$ and endpoints by $d_j(\delta_j)=x_j(H;\delta_j)$. Write $R h(t)=h(-t)$.

The second node in (1) has the transposed generator in its own physical forward clock. Variation of constants, with transposition reversing time order, gives
$$
 r(H)=\int_{-H}^H F_1(t;\delta_1) F_2(-t;\delta_2)\,dt .
$$
There is **no conjugation** in this formula. This also follows by pairing the second node with the backward adjoint using an ordinary bilinear product and differentiating. Since $\|F_j\|_2^2+|d_j|^2=1$,
$$
 4E=\mathbb E\left[
  \|F_1-\overline{R F_2}\|_2^2+|d_1|^2+|d_2|^2\right]. \tag{3}
$$
Here $E$ is the infidelity for a given policy. All fields on finite intervals may be extended by zero. In particular when the offsets are opposite the two fields in the **difference** use the same detuning, by reality of the controls.

## Cone at resonance

At zero detuning, writing $x=(p,f)$, the cone $p\ge |f|$ is invariant. In variables $p+f,p-f$ the off-diagonal entries of the generator are $1/4+w,1/4-w$, both nonnegative. Thus $p>|f|$ at every finite time when starting from $e_q$; bounded measurable controls suffice by the integrating-factor formula. A resonant state on this cone satisfies
$$
  S=p^2+f^2,\qquad S'=-f^2,\qquad f^2\le S/2 .
$$

\newpage

# 5 \quad A uniform expansion without expanding the clock

For an interval starting at $a$, let $y$ solve $y'=A(w)y+e_c h$. For complex inputs one has
$$
 |y(b)|^2+\int_a^b|y_c-h|^2
       =|y(a)|^2+\int_a^b|h|^2 . \tag{4}
$$
Thus for zero initial state, $|y(b)|\le\|h\|_2$ and $\|y_c\|_2\le2\|h\|_2$. The bounds do not depend on the duration. They also give the unique response with zero past at $-\infty$ for any $L^2$ input: approximate by truncated inputs, using (4) on differences.

Remove the qubit clock by setting $\tilde x(t)=e^{i\delta(t+H)}x(t;\delta)$. Its equation is
$$
 \tilde x'=A(w)\tilde x+i\delta e_c\tilde x_c .
$$
Let $x^0=(p,f)$ be the zero-offset emission and $z$ the response in (4) to $h=f$ with zero initial condition. Since $\|\tilde x_c\|_2\le1$, (4) applied twice gives
$$
 \begin{aligned}
 \|\tilde x_c-f\|_2&\le2|\delta|,\qquad
 |\tilde x(H)-x^0(H)|\le|\delta|,\\
 \|\tilde x_c-f-i\delta z_c\|_2&\le4\delta^2,\qquad
 |\tilde x(H)-x^0(H)-i\delta z(H)|\le2\delta^2 .
 \end{aligned} \tag{5}
$$
For the second line the input to the difference equation is $i\delta(\tilde x_c-f)$. Even for unbounded Gaussian offsets the second-line remainders are $O(\sigma^2)$ in root mean square for standard deviations $O(\sigma)$.

Taylor expansion of $e^{-i\delta(t+H)}$ on the entire interval would require a bound on the very duration being optimized. We retain that clock exactly until we have localization.

\newpage

# 6 \quad Admissible whole-line photons

Let $\mathcal M$ consist of real locally absolutely continuous $f$ with
$\int f^2=1$, $\int t^2 f^2<\infty$. In addition require the following for **both** $h=f$ and $h=Rf$:
$$
 S_h(t)=\int_t^\infty h^2,\qquad
 h(t)^2\le S_h(t)/2,\qquad
 (h'+h/2)^2\le [S_h(t)-h(t)^2]/16\quad\text{a.e.} \tag{6}
$$
The first inequality holds everywhere by continuity. Since $S_h'\ge-S_h/2$, $S_h$ stays positive at finite times. Set
$$
 p_h=\sqrt{S_h-h^2},\qquad w_h=(h'+h/2)/p_h .
$$
Then $p_h'=-w_h h$ and $h'=w_h p_h-h/2$. These are exactly the resonant emitter equations, from $(1,0)$ at $-\infty$ to zero at $+\infty$: $h$ is uniformly Lipschitz and in $L^2$, hence vanishes at either end. Strict $p_h>|h|$ follows by the cone argument from a sufficiently early time.

Write $z[h]$ for the two-vector response (4) to $h$ with control $w_h$, from zero at $-\infty$, and $Z[h]=z_c[h]$. Define
$$
 B_f=\tfrac12\big(Z[f]-R Z[Rf]\big),\qquad
 J(f)=\|t f-B_f\|_2^2 . \tag{7}
$$
For fixed control, every homogeneous state started at a finite time tends to zero in the future. Indeed any real vector is between $\pm K(p_h,h)$ in the invariant cone order at its starting time, for some finite $K$. Evolution preserves these inequalities, and $(p_h,h)$ tends to zero. This proves the assertion also for complex data by separation. By (4) and truncation of the forcing, $z[h](+\infty)=0$ as well.

Finally, (4) implies $\|Z[h]-h\|\le1$. Pairing $(p_h,h)$ with $z[h]$ gives $(x^T z)'=h^2-hZ[h]$, hence $\langle h,Z[h]\rangle=1$. In particular $\|B_f\|\le1$ and $\langle f,B_f\rangle=0$.

\newpage

# 7 \quad Fastest matched photon

Take any median $m$ for $f^2dt$ in (6). Both survival functions in their respective clocks equal $1/2$ there. Adding the two derivative bounds with opposite signs eliminates $f'$:
$$
 |f|\le (p_f+R p_{Rf})/4 .
$$
The bound extends to $m$ by continuity. Thus $f(m)^2\le1/10$. In the forward clock define $\theta=\arctan(|f|/p_f)$. Almost everywhere,
$$
 0\le\theta<\pi/4,\quad
 \theta'\le 1/4-\tfrac12\sin\theta\cos\theta,\qquad
 (\log S_f)'=-\sin^2\theta . \tag{8}
$$
At a zero set the derivative of the absolutely continuous absolute value vanishes almost everywhere on that set. At the median $\theta\le\arctan(1/2)$. Comparison with the maximal solution of (8), namely the angle of $(Q,C)$ from §3, gives
$$
  S_f(m+s)\ge S_0(s):=Q(s)^2+C(s)^2,\qquad
  S_{Rf}(-m+s)\ge S_0(s),\quad s\ge0 . \tag{9}
$$
The second conclusion uses the other clock. This bounds each tail separately, including for signed waveforms with several lobes.

## Attainment

The pair $(Q,C)$ solves the resonant equations with $w=1/4$. Its initial energy is $1/2$, so $f_0$ is normalized. For the reflected part let $P^2=1-Q^2-2C^2$ and $M=C-Q/4$ on $s\ge0$. Then
$$
 (P^2)'=2CM,\qquad
 (P^2/16-M^2)'=M(C-Q/2)\ge0.
$$
Both $M$ and $C-Q/2$ are nonnegative by the explicit formulas. Initially $P^2=2/5$ and $P^2/16-M^2=0$. Therefore $0\le M/P\le1/4$. The incoming branch solves the emission equations with precisely that control; the cone follows from its past limit. Hence $f_0\in\mathcal M$ and (9) is sharp on both sides.

\newpage

# 8 \quad What this proves about robustness

Let $T_0$ have density $f_0^2$ and $T$ density $f^2$, coupled by equal quantile. By (9), $D=T-m-T_0$ has the same weak sign as $T_0$, apart from the central quantile of probability zero. Therefore
$$
 \operatorname{Var}T=\operatorname{Var}T_0+
  2\mathbb E[T_0D]+\operatorname{Var}D\ \ge\ \operatorname{Var}T_0
    = 2\int_0^\infty s^2\frac{(s+4)^2}{160}e^{-s/2}\,ds=\frac{112}5 .
$$
The cross term uses $\mathbb E T_0=0$. Equality forces $D=0$ almost surely; continuity and strict positivity of the reference density then force a single overall sign. This centering argument matters: a bound about the median alone would not directly give a lower bound about the mean.

Translation of $f$ by $a$ translates $B_f$ by $a$, by (6)–(7). Thus $J$ changes by $2a\mathbb E T+a^2$. We may center the mean at zero. With or without this centering,
$$
 J(f)\ge(\|t f\|_2-1)^2\ge(\sqrt{112/5}-1)^2>13.9342 .
$$
One can also restrict a counterexample search: any improvement on (2) must, after centering, have variance less than $(1+\sqrt{J_{\rm fast}})^2$.

**Why the remaining question is not immediate.** Minimizing variance alone drops the response $B_f$. The matched control depends on both the local derivative and a tail integral, and the response propagates that dependence in time. In particular $J(f_0)$ is about $7.05$ above its variance. The bound $\|B_f\|\le1$ does not compare response terms of different shapes. Nor does the symmetry of the two devices force a minimizing waveform to be symmetric.

The next sections show that (7) is exactly the objective at small noise, including for policies that never match perfectly at any finite time.

\newpage

# 9 \quad A sharp cost for ending at a finite time

Let $E_0(H)$ be the infimum at zero offsets for fixed $H$. We claim
$$
 E_0(H)\sim S_0(H)/2\sim H^2 e^{-H/2}/160 . \tag{10}
$$
To prove the lower bound, take any sequence $H\to\infty$ of policies with vanishing error; other sequences cannot beat (10) along a subsequence with small ratio. In each emitter's forward clock let $f_j$ denote its resonant output. Form
$$
 h=\sqrt{(f_1^2+f_2^2)/2},\qquad S=1-\int_{-H}^t h^2,\quad p=\sqrt{S-h^2}.
$$
This is itself a resonant emission: differentiating the Euclidean norm and using Cauchy–Schwarz yields $|h'+h/2|\le p/4$. The cone bound holds by averaging. At zeros use absolute continuity as in (8). Equation (3) implies $S(H)\to0$ and $\|f_1-Rf_2\|\to0$. Hence $\|h-Rh\|\to0$ by the reverse triangle inequality applied to the two-component vectors with the reflected components exchanged; $S(0)\to1/2$.

On compact time intervals take locally uniform subsequential limits of $h,S$ by their uniform Lipschitz bounds. The derivative inequality persists by integration on subintervals. The limiting $h$ is even, so comparison of both derivative bounds at zero gives $h(0)^2\le1/10$ in the limit, just as at the median in §7. Only local convergence is used, not preservation of the full mass.

Starting at zero, (8) bounds $S(H)$ below by the energy of the constant-cap solution with the same initial $p(0),h(0)$. Its components at time $H$ are
$$
 e^{-H/4}\left(p(0)+\tfrac H4[p(0)-h(0)],\
                h(0)+\tfrac H4[p(0)-h(0)]\right).
$$
In the limit $p(0)-h(0)$ is at least $1/\sqrt{10}$. Thus $\liminf S(H)/S_0(H)\ge1$ and (3) gives $E\ge S(H)/2$.

\newpage

# 10 \quad Starting empty and measuring drift

For the matching upper bound in (10) the ideal incoming branch has a tiny but nonzero initial cavity field. Simply deleting it could cost the order we are estimating. Put $\epsilon=\sqrt{S_0(H)}$. Start each emitter with constant coupling $1/4$ until its cavity amplitude first equals $f_0(t)$ near $-H$; then use $u_0$ in that clock.

Indeed at $-H$ the difference is negative, and over a time $8\epsilon$ the constant-cap solution reaches $2\epsilon+O(\epsilon^2)$ while the target stays at most $(1+O(\epsilon))\epsilon$. The latter estimate follows from the bounded logarithmic derivative of $C$. At the crossing, both qubit components are $1+O(\epsilon^2)$, by integration for the ramp and by the incoming formula for the target. The two states then differ by $O(\epsilon^2)$ or less by contraction. The output difference from the target has squared integral $O(\epsilon^3)$ on the ramp and $O(\epsilon^4)$ thereafter by energy balance. Both terminal energies are $S_0(H)+O(\epsilon^3)$; symmetry of $f_0$ in (3) completes (10).

For bounded $H$, (3) and $S'\ge-S/2$ give $E_0(H)\ge e^{-H}/2$. These lower bounds will prevent an arbitrarily short clock from evading drift.

## Two independent coordinates for slow noise

In the next sections allow
$$
 \delta_1=\sigma X+\tau Y,\qquad \delta_2=-\sigma X+\tau Y ,
$$
with $X,Y$ independent standard normals. Take $0<\sigma<e^{-1}$ and put $L=\log(1/\sigma)$. Let $E_{\rm opt}(\sigma,\tau)$ be the infimum of the mean error. We prove for each fixed $\lambda\ge0$
$$
 \lim_{\sigma\downarrow0}\frac{E_{\rm opt}(\sigma,\lambda\sigma/L)}{\sigma^2}
       =\min_{\mathcal M}J+16\lambda^2 . \tag{11}
$$
The problem asked is whether the first term on the right equals (2). Section 15 treats independent node offsets of equal variance.

\newpage

# 11 \quad Localization with no upper time cutoff

Let $\mathcal D$ be the direct sum of the field difference and the two terminal vectors in (3), with root-mean-square norm $2\sqrt E$. Remove the common phase $e^{-i(\sigma X H+\tau Y t)}$ from the difference, and the respective qubit clocks from the endpoints. Denote the resulting rotating-frame node quantities by tildes as in §5. The field difference becomes
$$
 e^{-i\phi}\tilde F_1-e^{i\phi}\overline{R\tilde F_2},\qquad
 \phi=\sigma Xt+\tau YH .
$$
Replace all tilde quantities by their resonant values $f_j,d_j^0$, leaving $\phi$ unchanged. By (5) the norm of the change is $O(\sigma+\tau)$ uniformly over policies. Write $f=f_1,g=R f_2$. The squared norm after replacement is
$$
 D^2=|d_1^0|^2+|d_2^0|^2+\int (f^2+g^2-2Kfg),\quad
 K(t)=\exp[-2(\sigma^2t^2+\tau^2H^2)] . \tag{12}
$$
The integrand is $(1-K)(f^2+g^2)+K(f-g)^2$, and also at least $(f-g)^2/2$ by diagonalization. Thus the resonant error of the same policy is at most $D^2/2$. Also $D^2\ge2(1-e^{-2\tau^2H^2})$ by Cauchy–Schwarz.

For (11), take any sequence with $E=O(\sigma^2)$. Then $D=O(\sigma)$, both endpoints are $O(\sigma)$ at resonance and $\|f-g\|=O(\sigma)$. By (10), $H\to\infty$ and $\liminf H/L\ge4$. Moreover $\tau H=O(\sigma)$ and
$$
 \int\min(t^2,\sigma^{-2})(f^2+g^2)\,dt=O(1) \tag{13}
$$
by $1-e^{-2x}\ge (1-e^{-2})\min(x,1)$ for $x\ge0$. This implies tightness even when $\lambda=0$ and $H/L$ is unbounded.

\newpage

# 12 \quad A compactness argument for the response

Take a subsequence realizing the lower limit under consideration and then further subsequences. The two resonant states are bounded and uniformly Lipschitz on every fixed interval for all sufficiently large $H$. By compactness there and (13), $f,g$ converge locally uniformly and strongly in $L^2(\mathbb R)$ to the same real function $h$. No mass escapes: the limsup of the mass outside $[-M,M]$ is $O(M^{-2})$. Its limit has unit norm and finite second moment by (13) on expanding compact sets.

In emitter clocks the qubit components converge locally uniformly to $p_h,p_{Rh}$ by the energy identity, positivity and strong convergence. The controls, bounded in $L^\infty$, have local weak-star subsequences. Passing in the integral equations using uniform state convergence shows the limit controls equal $w_h,w_{Rh}$ a.e.; in particular $h\in\mathcal M$. This handles arbitrarily fast switching, without assuming pointwise convergence of any pulse.

The first-order responses in (5) converge locally uniformly to $z[h],z[Rh]$. Indeed (4) bounds their norms and their equations give local equicontinuity. Each subsequential limit solves the corresponding equation by the same weak-star argument; its remote past vanishes by (4) on the past tail and tightness. This determines the limit uniquely.

## The imaginary part cannot be canceled by a resonant mismatch

Pass to a subsequence with $\tau H/\sigma\to a\ge4\lambda$. On each fixed interval the imaginary part of the rotated field difference, divided by $\sigma$, converges in mean square to
$$
 -2X(t h-B_h)-2aY h .
$$
In fact the zeroth-order real mismatch contributes only through $-(f+g)\sin\phi$ to the imaginary part. The linear responses enter as
$\cos\phi\,(\delta_1 z_{1,c}+\delta_2 Rz_{2,c})$. Use (5), $\tau/\sigma\to0$, and bounded Gaussian moments. Dropping all other squared costs, then increasing the interval to the line, gives
$$
 \liminf E/\sigma^2\ge J(h)+a^2 .
$$
Independence of $X,Y$ removes the cross term. No second-moment convergence of the finite traces has been assumed.

\newpage

# 13 \quad Replacing long tails

For recovery in (11) we will need matched shapes whose tails die sufficiently fast. This is not automatic from a finite second moment.

**Tail replacement.** For $h\in\mathcal M$, keep it on $[-M,M]$. At $M$ continue the forward emitter with $w=\pm1/4$ having the sign of $h(M)$ (either sign at zero), and do the same independently for the reverse emitter at its own $M$. These continuations define $h_M$ outside the interval. For the right tail its state after elapsed time $r$ has the formula of §9 with starting values $p_h(M),|h(M)|$, restoring the sign to the emitted field. In particular its surviving energy is bounded by
$$
 C S_h(M)(1+r)^2 e^{-r/2}
$$
for an absolute constant $C$, and its integrated tail power is exactly $S_h(M)$. The reverse construction preserves the other tail mass as well. The entire shape is continuous, normalized and locally absolutely continuous.

On the new right tail the forward bound in (6) is automatic. For the opposite clock its survival is at least $1-S_h(M)$, the field is at most $\sqrt{S_h(M)}$ in magnitude and $|-h_M'+h_M/2|\le(1+1/4)\sqrt{S_h(M)}$ by the forward equations. Thus for all sufficiently large $M$ the reverse inequalities hold there too. The other end is identical. Inside the cut the survival functions have not changed. Hence $h_M\in\mathcal M$.

We have $h_M\to h$ in $L^2$ also with weight $t^2$, since the new weighted right tail is bounded by $C'(M^2+1)S_h(M)=o(1)$ and similarly on the left. For either clock (4) makes the incoming response small at $-M$; over the common interval the controls and forcing coincide, so the homogeneous difference has small output norm and small endpoint. At $M$ the original response tends to zero by §6. Apply (4) on the outgoing tail to each response separately. Thus both response fields converge strongly in $L^2$ and $J(h_M)\to J(h)$.

\newpage

# 14 \quad Recovery by finite-duration controls

Fix a replaced shape $h=h_M$ first. Use its two emission controls restricted to $[-H,H]$, with
$$
 H=4L+8\log L .
$$
In the physical clock the second control is reversed. Initialize both auxiliary emissions at $e_q$. The survival at $H$ in each full emission is $O_M((1+H)^2 e^{-H/2})=o(\sigma^2)$ by §13. At $-H$ the ideal initial states differ from $e_q$ by $o(\sigma)$: the missing early mass has the same tail bound in the opposite clock and the initial cavity amplitude obeys (6) also in that clock.

By homogeneous energy balance each finite resonant output, extended by zero, differs in $L^2$ from its ideal one by $o(\sigma)$, counting both missing tails. Resonant terminal states are $o(\sigma)$. By (4), finite response fields converge strongly in $L^2$ to their full-line counterparts and the terminal response vectors tend to zero: the initial response discrepancies tend to zero, forcing differences vanish in $L^2$, and §6 controls the far endpoint.

In the rotated difference of §11 replace the resonant fields by the ideal ones, at $o(\sigma)$ cost in norm. The resonant part is then $-2i h\sin\phi$. Division by $\sigma$ gives convergence in mean square to $-2i h(Xt+4\lambda Y)$ by the second moment of $h^2$ and $\tau H/\sigma\to4\lambda$. The response terms divided by $\sigma$ converge to $2i X B_h$ by strong convergence and dominated convergence on the fixed limiting fields. The remainders after division vanish by (5), and the divided rotating-frame terminal vectors tend to zero in mean square. Thus
$$
 \lim E/\sigma^2=J(h_M)+16\lambda^2 .
$$
Now take $M\to\infty$ and infimize over the original shapes. Combined with §12 this proves (11) with an infimum. To see attainment, choose finite policies within $o(\sigma^2)$ of the infimum at $\lambda=0$ along a sequence tending to zero. The upper bound makes their costs $O(\sigma^2)$, so §12 produces an actual minimizing shape.

\newpage

# 15 \quad Comparison: independent qubit offsets

Let each physical offset have standard deviation $\rho$ and let them now be independent centered normals. Equivalently set $\sigma=\tau=\rho/\sqrt2$ in §§10–11. Write $\ell=\log(1/\rho)$. Then
$$
 \inf E\sim 8\rho^2\ell^2 . \tag{14}
$$
Here the $\sigma^2$ term from (11) cannot just be extrapolated to an unbounded $\lambda$.

**Upper bound.** Use $f_0$ as in §14 with $H=4\ell+8\log\ell$. In (12), neglecting the $o(\rho)$ norm error from initialization and truncation, the ideal fields give
$$
 D_{\rm ideal}^2=2\int(1-e^{-\rho^2(t^2+H^2)})f_0^2
 \le 2\rho^2(H^2+112/5).
$$
Here one may extend the clock formula to all real times on the missing tails. The change in root-mean-square norm between the clock-only and true difference is $O(\rho)$, negligible relative to $\rho\ell$.

**Lower bound.** Along a competitive sequence $D=O(\rho\ell)$ and the resonant error is $O(\rho^2\ell^2)$. By (10) we again need $\liminf H/\ell\ge4$. Equation (12) gives
$$
 D^2\ge 2(1-e^{-\rho^2H^2}),\qquad \rho H\to0 .
$$
Hence $2\sqrt E\ge D-O(\rho)\ge (\sqrt2-o(1))\rho H$. This gives (14).

**Interpretation.** The shared drift in §10 is multiplied by the whole half-duration, whereas the opposite drift is multiplied by the centered emission time. For an independent drift, the first effect dominates. For exactly opposite shifts the second effect and the cavity response survive on the same scale. Our results apply to (1) with number-conserving real exchange. Active refocusing, extra modes, nonzero delay, and observation-based control can change the problem.

\newpage

# 16 \quad Enclosing the proposed coefficient

The checker in [bounds.py](bounds.py) encloses (2) for the specified pulse only. Here are the truncation and validation details. Put $D=160$, $e=\sqrt{S_0(D)}$, and start the response at time $-D$ from zero with the exact forcing $f_0$. Call the computed response $y$, its final norm at most $b$, and the integral on $[-D,D]$ with $y$ in place of $z$ equal to $I$.

By (4), $|z(-D)|\le e$. Homogeneous energy balance bounds $\|z_c-y_c\|$ inside by $e$, and $|z(D)|\le b+e$. On the early exterior tail $\|z_c\|\le2e$ and on the late exterior tail $\|z_c\|\le b+3e$. Indeed (4) gives $\|z_c\|\le |z(D)|+2e$ there. The odd projection $(I_{\rm op}-R)/2$, where $I_{\rm op}$ denotes the identity, is contractive on each of the symmetric regions. Thus with
$$
 U=\left(2\int_D^\infty s^2 C(s)^2\,ds\right)^{1/2}
       + b+[1+2(\sqrt2+1)]e
$$
we have $U$ bounding the exterior norm since $1+2(\sqrt2+1)>5$. For $\sqrt I>e$,
$$
 (\sqrt I-e)^2\le J_{\rm fast}\le(\sqrt I+e)^2+U^2.
$$
The weighted tail is integrated by the recursion
$M_j=2D^j e^{-D/2}+2jM_{j-1}$ for the monomials of degree $j\ge1$, starting from $M_0=2e^{-D/2}$.

## Numerical check

With ball arithmetic at 200 bits the finite integral is within $10^{-16}$ of $29.4497955633962704$, $e<8\,10^{-17}$, $b<1.3\,10^{-13}$, $U<1.4\,10^{-13}$. These imply the wider interval in §1. The example uses exact decimal comparisons by cross multiplication. The program cannot certify a lower bound on the optimal cost by enclosing one trial.

\newpage

# 17 \quad Validating the local computations

The two branches are smooth functions of $s=|t|$ right up to zero on their respective sides. On each cell of width $1/8$, compute Taylor coefficients through index 22 by the response equation in $s$, using sign $-1$ on the early branch and $+1$ on the late branch. The series coefficients are normalized derivatives. For example, if $a_j,b_j$ denote the two components at order $j$, and the sign is $\epsilon$, then
$$
 (j+1)a_{j+1}=-\epsilon\sum_{k=0}^j u_{j-k} b_k,\qquad
 (j+1)b_{j+1}=\epsilon\left(\sum_{k=0}^j u_{j-k}a_k-b_j/2+C_j\right).
$$
All elementary series operations use Arb balls via python-flint. To bound the order-22 coefficient over a cell, seed the time by the full cell plus a formal variable, and the state by a box enclosing its range. The recurrence then encloses the normalized derivative at every possible intermediate point. Use orders 0 through 21 at the starting point and the cell coefficient for the Lagrange remainder.

**State propagation.** Both steps are forward in physical time, even though the early branch uses a negative step in $s$. Recenter at each step. Carry forward the previous Euclidean error radius unchanged by contraction and add the sum of the new component radii. For the exact zero-start solution (4) gives $|y|\le1$. The path started from a recentered value is within $1/4$ of that solution throughout the next step by the radius check and contraction. So the box $[-2,2]^2$ is sufficient for the propagation remainders.

**Integration.** At each left endpoint in $s$ use enclosing boxes for both states, with the stored early values read in reverse. For the remainder use $[-1,1]^2$ for each actual state. Apply the same Taylor rule directly to twice the square in (2), with $y$ substituted, integrating each term, hence an order-22 remainder coefficient multiplied by $(1/8)^{23}/23$. If a comparison cannot be certified, the checker does not accept. The proof uses enclosures, not agreement of successive grids.

\newpage

# 18 \quad Checks and possible ways to refute the conjecture

A single shape in (6) with $J(f)<J_{\rm fast}$ would suffice. Grid points alone do not check (6) between samples or at infinity. One can instead describe a shape by piecewise formulas and bound its two response equations. Translation should first be fixed by centering. A proof of equality must also deal with signs and asymmetric shapes.

## Exploratory calculations

The following are numerical diagnostics, not rigorous bounds. For the finite experiment [direct.py](direct.py) evolves (1), augmented by the output-port loss, with unmodified truncated controls from §3, $H=100$. The single Gaussian integral uses 20 Gauss–Hermite nodes. The nonnegative expression in §2 avoids subtracting almost equal floating-point numbers.

| $\sigma$ | $10^{-2}$ | $10^{-3}$ | $10^{-4}$ | $10^{-5}$ | $10^{-6}$ |
|:---|---:|---:|---:|---:|---:|
| $E/\sigma^2$ | 29.06119 | 29.44583 | 29.44976 | 29.44980 | 29.44980 |

At any fixed $H$ there is ultimately a truncation floor. This table is not a limit argument.

The code [stress.py](stress.py) independently samples the controls in (6) and integrates the response by a fourth-order method on two grids. It compares the reference with:

* the signed photons $\sqrt{2/b}\,(t/b)e^{-|t|/b}$ for $b=4,6,8$;
* square roots of intensity mixtures of two translated reference pulses, with weights $1-\eta,\eta$ at $-\eta d,(1-\eta)d$, where $\eta=0.2,0.5$ and $d=0.2,2,6$.

Computed reference cost: $29.44979556$. Smallest observed signed cost: $56.1844$. Smallest observed mixture cost: $29.4574$. Grid tests of the cap are diagnostic only. Intensity mixtures in fact preserve (6): differentiate the Euclidean norm of the vector of weighted amplitudes as in §9, in each clock. This operation need not preserve optimality for the response cost.

Neither these families nor a stationarity check on the reference would exhaust all possible controls.

\newpage

# 19 \quad Prior work and scope

[1] J. I. Cirac, P. Zoller, H. J. Kimble and H. Mabuchi, [Quantum state transfer and entanglement distribution among distant nodes in a quantum network](https://arxiv.org/abs/quant-ph/9611017), *Phys. Rev. Lett.* **78**, 3221 (1997). The symmetric emission and reversed capture construction, including constant coupling on the latter half, is the starting point here.

[2] S. A. Batool, I. Arrazola and P. Rabl, [Noise-protected quantum state transfer between distant nodes in a quantum network](https://arxiv.org/abs/2612.34371v1), 21 December 2026. See (1), (5)–(11) and Appendices A and B. Their pulse construction gives §3 in the critical case, up to phase conventions. Their undriven error estimate uses independent shifts and an effective decay description. Their active protection strategies are outside (1). We have not interpreted their use of “optimal” as a proof about the infimum here.

[3] A. N. Korotkov, [Flying microwave qubits with nearly perfect transfer efficiency](https://arxiv.org/abs/1103.0592), *Phys. Rev. B* **84**, 014510 (2011). Tunable resonator–line couplers, exponential tails and sensitivity to detuning. Here the cavity linewidth stays fixed and the internal exchange is controlled.

[4] W.-L. Li, G. Zhang and R.-B. Wu, [On the control of flying qubits](https://arxiv.org/abs/2111.00143), *Automatica* **143**, 110338 (2022). General input–output framework.

[5] X. Dong et al., [Quantum optimal control theory for the shaping of flying qubits](https://arxiv.org/abs/2404.09487), *Phys. Rev. Applied* **23**, 044045 (2025). Finite-device shaping objectives and numerical controls.

[6] X. Deng et al., [Unified Framework for Quantum State Transfer through Multimode Channels](https://arxiv.org/abs/2612.33283v1), December 2026. Exact finite-link control with returns, in contrast to a one-way Markov link.

The equality in §1 is a new question to our knowledge, not attributed to these authors. The independent-noise and crossover results are offered for review here, not quoted as results of [2]. No claim about arbitrary active transfer protocols is intended.
