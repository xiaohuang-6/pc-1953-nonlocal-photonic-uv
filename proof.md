# Exact Analytic Theorems, Certified Arb/Krawczyk Bounds, and Primary-Source Audit for Microscopic Short-Wavelength Nonlocal Regularization of Photonic Band Topology (`PC-1953`)

**Problem ID:** `PC-1953` (`PC-001953`) — *Microscopic short-wavelength nonlocal regularization of photonic band topology in weakly dissipative dispersive media*  
**Claim type:** **Partial result** (builds explicitly on prior accepted submission `#3074`, `QingyunQian`, commit `49ead0ca201546d3d63c1082e61b84fa752469ec`, closing its open boundary-decay, general-$N_{\max}$ Hermite–Vlasov, analytical electromagnetic Vlasov–Bernstein Gap 1, and certified EP-ring problems, while adding exact wedge-singularity, Feibelman surface-response passivity, LDOS UV-finiteness theorems, and a byte-exact primary-source LaTeX audit).

---

## 0. Scope, Relationship to Prior Submission `#3074`, and Conventions

### 0.1 What Prior Submission `#3074` Established and Left Open
In Physics Commons issue `#3074` (accepted 2026-12-18), `QingyunQian` analyzed a magnetized electron plasma ($n$-InSb, Voigt geometry) and a 2D dispersive photonic crystal, establishing:
- **Finite-dimensional Schur-complement checks** restricted (after Revision 2) strictly to $N_{\max} = 1, \dots, 6$ at $\omega_c = +0.6\,\omega_p^*$, explicitly noting that *no analytic boundary-decay bound at large $k$ and large $|\xi|$* had been supplied and that *all $N_{\max} \ge 1$ and both signs of $\omega_c$ remained open*.
- **Numerical computation** of $C_{\mathrm{gap},1}[\mathcal{D}_{\mathrm{em}}^{\mathrm{VB}}] = -1.000000$ and $C_{\mathrm{gap},2}[\mathcal{D}_{\mathrm{em}}^{\mathrm{VB}}] = +0.999880$ at $\omega_c/\omega_p^* = 0.80$, while noting that the uncoupled untruncated Vlasov operator retains constant nonzero interband Berry curvature (so $C_{\mathrm{gap}}[M_{\mathrm{Vlasov}}]$ diverges rather than vanishing) and leaving the full coupled infinite-dimensional invariant as Conjecture 2.1.
- **Dispersive photonic-crystal quantization** on $\mathbb{T}^2$ and **floating-point EP-ring root-finding** for Gap 2.

### 0.2 New Contributions Proved and Certified Here
1. **Theorem 1 (Schur Transgression, Boundary-Decay Bounds, and All-$N_{\max}$ Chiral Hermite–Vlasov Structure):** Proves the exact non-Abelian Cartan transgression identity and explicit frequency-cap and lateral-cylinder boundary-decay bounds for the Volovik–Silveirinha Schur homotopy across full-cutoff, hydrodynamic, Bohm–hydro, odd-viscosity, and gapped Hermite–Vlasov realizations; proves **unconditionally for all $N_{\max} \ge 0$ and all $\kappa \in \mathbb{R}$** the exact chiral block factorization, zero-mode lower bound $\dim\ker M_{\mathrm{mat}}^{(N_{\max})}(k\hat{\mathbf{x}}) \ge \lfloor N_{\max}/2\rfloor + 1$, exact closed-form cubic Chern formula $S(N_{\max})$ for both signs of $\omega_c$; proves symbolically for $N_{\max}=1,2,3,4$ (and Arb-certifies for $N_{\max}=1,\dots,8$) the exact monomial identity $\det(D(\kappa)^\dagger D(\kappa) - I_{d_{\mathrm{odd}}}) = \kappa^{2 d_{\mathrm{odd}}}\det(D_1^T D_1)$ and strict spectral gap $|\lambda| \ge 1$ (leaving the all-$N_{\max} \ge 9$ proof of $\sigma_{\min}(D(\kappa)) \ge 1$ explicitly open).
2. **Theorem 2 (Unconditional Proof of $W_3[\mathcal{D}_{\mathrm{em}}^{\mathrm{VB}}; \omega_{\mathrm{gap},1}] = -\operatorname{sgn}(\omega_c)$, Passivity/Kramers–Kronig, and Exact Gordeyev UV Series):** Upgrades `#3074`'s single-point numerical value $-1.000000$ into a **general analytic theorem** valid for all $\omega_c \in \mathbb{R}\setminus\{0\}$, $\omega_p > 0$, $\varepsilon_\infty > 0$, $v_{\mathrm{th}}, v_F > 0$, both classical Maxwellian and 3D $T=0$ degenerate Fermi-gas kinetics, and all passive $\gamma \ge 0$ keeping Gap 1 open, via a low-frequency passive convex homotopy to the full-cutoff model with native Arb certificate $Q_t(\delta, k) < 0$. Also derives and verifies the exact leading *and* subleading Gordeyev UV asymptotic expansions for $\chi_L$, $\chi_T$, and $\varepsilon_g$.
3. **Theorem 3 (Ferrite Wedge Singularity Theorem for `arXiv:2508.12704`, Feibelman Surface-Response Passivity, and LDOS UV-Finiteness Hierarchy):** Proves a closed-form formula for the wedge singularity exponent $\nu(\omega; \alpha)$ in Silveirinha (`arXiv:2508.12704`, Phys. Rev. B **113**, 035103 (2026), DOI `10.1103/lrh6-7np9`) with $\operatorname{Im} e^{i\pi\nu} = 2\alpha\omega^2\omega_m(4\omega_0 + 3\omega_m)/|\cdots|^2 > 0$ strictly for all $\alpha, \omega, \omega_0, \omega_m > 0$, proving why loss alone leaves $|H| \sim \rho^{\operatorname{Re}\nu-1}$ unbounded and $\mathbf{S}_n \sim \rho^{-1}$ non-integrable while the spatial-averaging kernel $F(k) = (1+k^2/k_{\max}^2)^{-1}$ forces $\nu \in \mathbb{Z}_{>0}$. Also derives exact $O(k_\parallel)$ Feibelman–hydrodynamic matching $d_\perp^{\mathrm{HD}} = -1/\kappa$, proves a sign-reversal caveat on the isolated Feibelman passivity inequality in `arXiv:2503.00519` (`Christensen.tex` line 204), and certifies the five-model near-field LDOS $z \to 0^+$ scaling hierarchy (including strictly finite $z = 0^+$ limits for quantum Bohm–hydro and Gaussian spatial averaging).
4. **Theorem 4 (Krawczyk/Arb-Certified Gap 2 EP Rings and All-Loss Gap 1 Stability):** Reduces the quintic EP condition to the eliminant $Q_{\mathrm{EP}} = A'B - AB' = 0$ with $k_{\mathrm{EP}}^2 = -A/B > 0$, proves the exact zero-bias limit root $(\omega_{\mathrm{EP}}, \gamma_{\mathrm{EP}}) = (e^{-i\pi/6}, 1)$, certifies 7 EP-ring enclosures across $\omega_c/\omega_p^* \in [1/20, 1]$ via rigorous 3-variable Krawczyk contraction in Arb (box radius $\rho = 10^{-18}$, contraction $\alpha_K < 10^{-13}$), and certifies all-loss Gap 1 stability $\operatorname{Re}\omega_{+1}(0;\gamma) > 0$.
5. **Section 5 (Primary-Source LaTeX & Equation Audit):** Reports 10 byte-verified typographical/sign/dimensional errors across `arXiv:2503.00519` and `arXiv:2110.10768`, and confirms 5 key primary-source equations (`Khurgin.tex`, `arXiv:2508.12704`, `arXiv:2410.09906`, `arXiv:1911.01463`, `arXiv:2110.10768`) symbolically with zero discrepancy.

### 0.3 Conventions and Units
We use harmonic time-space dependence $e^{i(\mathbf{k}\cdot\mathbf{r} - \omega t)}$ and normalized electromagnetic units ($\omega_p^* = \omega_p/\sqrt{\varepsilon_\infty} = 1$, $c/\sqrt{\varepsilon_\infty} = 1$, $\varepsilon_0 = \mu_0 = 1$) in Theorems 1, 2, and 4 unless dimensionful parameters ($\omega_p, \omega_c, \varepsilon_\infty$) are written explicitly. Static magnetic bias is $\mathbf{B}_0 = B_0\hat{\mathbf{z}}$ with $\omega_c = e B_0/m^* \in \mathbb{R}\setminus\{0\}$ (allowing both signs of $B_0$). In Theorem 3A (ferrite wedge), we match `arXiv:2508.12704` Eq. (1) directly: $\omega_0 > 0$, $\omega_m > 0$, damping parameter $\alpha \ge 0$, $A = \omega_0 - i\alpha\omega$.

---

## 1. Theorem 1: Schur-Complement Transgression, Boundary-Decay Bounds, and All-$N_{\max}$ Hermite–Vlasov Structure

### 1.1 Statement

**Theorem 1A (Non-Abelian Cartan Transgression & Boundary-Decay Theorem).**  
Let $\mathcal{L}(\omega, \mathbf{k}) = \begin{pmatrix} N(\mathbf{k}) - \omega I_3 & B(\mathbf{k}) \\ C(\mathbf{k}) & M_{\mathrm{mat}}(\omega, \mathbf{k}) \end{pmatrix}$ be a $C^1$ family of $(3+d)\times(3+d)$ invertible matrices on the vertical line $\Sigma = \{(\omega_{\mathrm{gap}} + i\xi, \mathbf{k}) : \xi \in \mathbb{R}, \mathbf{k} \in \mathbb{R}^2\}$, with $M_{\mathrm{mat}}(\omega, \mathbf{k}) = H_{\mathrm{mat}}(\mathbf{k}) - \omega I_d$ (for passive models, $H_{\mathrm{mat}}$ has spectrum in $\{\operatorname{Im}\omega \le 0\}$) and Schur complement $\mathcal{D}_{\mathrm{em}} = N(\mathbf{k}) - \omega I_3 - B M_{\mathrm{mat}}^{-1} C$. Define the Maurer–Cartan 3-form and Volovik–Silveirinha winding integral
$$\omega_3(A) = -\frac{1}{24\pi^2}\operatorname{Tr}\!\left[(A^{-1} dA)^{\wedge 3}\right], \qquad W_3[A; \omega_{\mathrm{gap}}] = \lim_{K\to\infty}\lim_{\Xi\to\infty} \int_{\Omega_{K,\Xi}} \omega_3(A),$$
where $\Omega_{K,\Xi} = \{(\xi, \mathbf{k}) : |\xi| \le \Xi, |\mathbf{k}| \le K\}$. Consider the Schur factorization homotopy ($t \in [0, 1]$):
$$A_t = U_t \begin{pmatrix} \mathcal{D}_{\mathrm{em}} & 0 \\ 0 & M_{\mathrm{mat}} \end{pmatrix} V_t, \qquad U_t = \begin{pmatrix} I_3 & t B M_{\mathrm{mat}}^{-1} \\ 0 & I_d \end{pmatrix}, \qquad V_t = \begin{pmatrix} I_3 & 0 \\ t M_{\mathrm{mat}}^{-1} C & I_d \end{pmatrix}.$$
1. *(Exact transgression identity):* For every $t \in [0, 1]$,
   $$\partial_t \omega_3(A_t) = d\alpha_2(A_t), \qquad \alpha_2(A_t) = -\frac{1}{8\pi^2}\operatorname{Tr}\!\left[(A_t^{-1}\partial_t A_t)(A_t^{-1} dA_t)^{\wedge 2}\right].$$
2. *(Frequency-cap vanishing, $\Xi \to \infty$ at fixed $K$):* If $\|B(\mathbf{k})\|, \|C(\mathbf{k})\|, \|H_{\mathrm{mat}}(\mathbf{k})\|, \|\nabla_{\mathbf{k}} B\|, \|\nabla_{\mathbf{k}} C\|, \|\nabla_{\mathbf{k}} H_{\mathrm{mat}}\|$ are uniformly bounded on $|\mathbf{k}| \le K$, then for $|\xi| \to \infty$ uniformly on $|\mathbf{k}| \le K$,
   $$\|A_t^{-1}\| = O(|\xi|^{-1}), \qquad \|A_t^{-1}\partial_t A_t\| = O(|\xi|^{-1}), \qquad \|A_t^{-1}\partial_{k_j} A_t\| = O(|\xi|^{-1}),$$
   so $|\alpha_2(A_t)|_{dk_x \wedge dk_y}| = O(|\xi|^{-3})$ (and hence the cap integral over $|\mathbf{k}| \le K$ vanishes as $O(K^2/\Xi^3) \to 0$ as $\Xi \to \infty$ at every fixed $K$).
3. *(Lateral-cylinder vanishing, $K \to \infty$ after $\Xi \to \infty$):* Suppose on $|\mathbf{k}| = K$ (uniformly in $\xi \in \mathbb{R}$) that $\inf_{\xi,|\mathbf{k}|=K}\sigma_{\min}(\mathcal{D}_{\mathrm{em}}) \ge c_D(K + |\xi|)$ (or $\ge c_D > 0$), $\inf_{\xi,|\mathbf{k}|=K}\sigma_{\min}(M_{\mathrm{mat}}) \ge c_M(1 + |\xi|)$, and $\|B\|, \|C\| \le C_0 K^{-\beta}$ ($\beta \ge 0$) with $\|\nabla_{\mathbf{k}} B\|, \|\nabla_{\mathbf{k}} C\| \le C_1 K^{-\beta - 1}$. In particular, for the full-cutoff $5\times 5$ model ($\beta = 1$), pure hydrodynamic ($6\times 6$), Bohm–hydro ($6\times 6$), and static odd-viscosity ($6\times 6$) models, the lateral boundary integral $\int_0^1 dt \int_{|\mathbf{k}|=K} \int_{-\infty}^\infty \alpha_2(A_t) \to 0$ as $K \to \infty$. Consequently,
   $$W_3[\mathcal{L}; \omega_{\mathrm{gap}}] = W_3[\mathcal{D}_{\mathrm{em}}; \omega_{\mathrm{gap}}] + W_3[M_{\mathrm{mat}}; \omega_{\mathrm{gap}}].$$

**Theorem 1B (All-$N_{\max}$ Chiral Factorization, Zero-Mode Index, and Closed-Form Chern Formula for Hermite–Vlasov–Maxwell).**  
For any integer $N_{\max} \ge 0$, let $\mathcal{F}_{N_{\max}} = \operatorname{span}\{|n_x, n_y\rangle : n_x, n_y \ge 0,\; n_x + n_y \le N_{\max}\}$, with $K_x = a_x + a_x^\dagger$, $L_z = -i(a_x^\dagger a_y - a_y^\dagger a_x)$, and $M_{\mathrm{mat}}^{(N_{\max})}(k\hat{\mathbf{x}}) = \omega_c(L_z + \kappa K_x)$ where $\kappa = v_{\mathrm{th}} k / \omega_c \in \mathbb{R}$. Then:
1. *(Exact chiral decomposition — unconditional for all $N_{\max} \ge 0$, all $\kappa \in \mathbb{R}$):* Partitioning $\mathcal{F}_{N_{\max}} = \mathcal{F}_{\mathrm{even}} \oplus \mathcal{F}_{\mathrm{odd}}$ by parity $(-1)^{n_x}$ gives dimensions
   $$d_{\mathrm{even}} - d_{\mathrm{odd}} = \lfloor N_{\max}/2 \rfloor + 1,$$
   and renders $M_{\mathrm{mat}}^{(N_{\max})}(k\hat{\mathbf{x}})$ strictly block off-diagonal:
   $$M_{\mathrm{mat}}^{(N_{\max})}(k\hat{\mathbf{x}}) = \omega_c \begin{pmatrix} 0 & D(\kappa) \\ D(\kappa)^\dagger & 0 \end{pmatrix}, \qquad D(\kappa) = D_0 + \kappa D_1 : \mathcal{F}_{\mathrm{odd}} \to \mathcal{F}_{\mathrm{even}}.$$
   Hence $\dim\ker M_{\mathrm{mat}}^{(N_{\max})}(k\hat{\mathbf{x}}) \ge \lfloor N_{\max}/2\rfloor + 1$ for *all* $k \in \mathbb{R}$. Extending parity by assigning $(E_x, B_z)$ even and $E_y$ odd renders the full coupled matrix $H_{\mathrm{VM}}^{(N_{\max})}(k\hat{\mathbf{x}})$ strictly chiral as well, guaranteeing $\dim\ker H_{\mathrm{VM}}^{(N_{\max})}(k\hat{\mathbf{x}}) \ge \lfloor N_{\max}/2\rfloor + 2$ for *all* $k \in \mathbb{R}$, with zero-mode spin trace $\operatorname{Tr}[P_0 S_z] \equiv 0$ identically (since $S_z$ is purely off-diagonal between even and odd sectors).
2. *(Exact $k \to 0^+$ and $k \to \infty$ projector traces and closed-form Chern formula — conditional on gap preservation $|\omega_n(\mathbf{k})| \ge |\omega_c|$ for all nonzero modes):* Define
   $$S(N_{\max}) \equiv \sum_{N=1}^{N_{\max}} \sum_{\substack{m\in\{-N,-N+2,\dots,N\}\\ m>0}} m = \begin{cases} \dfrac{r(r+1)(4r+5)}{6}, & N_{\max} = 2r, \\[6pt] \dfrac{(r+1)(r+2)(4r+3)}{6}, & N_{\max} = 2r+1. \end{cases}$$
   For any $\omega_{\mathrm{gap}} \in (0, \min(\omega_-, |\omega_c|))$ and either sign $\omega_c \in \mathbb{R}\setminus\{0\}$, whenever $\sigma_{\min}(D(\kappa)) \ge 1$ for all $\kappa \in \mathbb{R}$, the exact rotational Stokes theorem gives:
   $$C_{\mathrm{gap},1}\!\left[M_{\mathrm{mat}}^{(N_{\max})}\right] = \operatorname{sgn}(\omega_c)\, S(N_{\max}), \qquad C_{\mathrm{gap},1}\!\left[H_{\mathrm{VM}}^{(N_{\max})}\right] = \operatorname{sgn}(\omega_c)\big(S(N_{\max}) - 1\big) \sim +\frac{N_{\max}^3}{12}\operatorname{sgn}(\omega_c).$$
3. *(Exact monomial determinant identity & certified gap stability for $N_{\max} = 1, \dots, 8$):* Define
   $$c_{N_{\max}} \equiv \det(D_1^T D_1) = \prod_{L=2}^{N_{\max}+1} \big(2\lceil L/2\rceil - 1\big)!! \in \{1, 3, 9, 135, 2025, 212625, 22325625, 21097715625, \dots\}.$$
   For $N_{\max} = 1, 2, 3, 4$, we prove **symbolically** (exact determinant in $u = \kappa^2/2$ for $N_{\max} \le 3$; exact integer evaluation at $16 = \dim + 1$ points for $N_{\max} = 4$) that
   $$\det\!\left(D(\kappa)^\dagger D(\kappa) - I_{d_{\mathrm{odd}}}\right) \equiv c_{N_{\max}}\,\kappa^{2 d_{\mathrm{odd}}} \qquad \forall\,\kappa \in \mathbb{C},$$
   which together with Arb-certified positive definiteness of $D(1)^\dagger D(1) - I_{d_{\mathrm{odd}}}$ (all leading principal minors strictly positive) **rigorously proves** $\sigma_{\min}(D(\kappa)) > 1$ for *all* $\kappa \in \mathbb{R}\setminus\{0\}$ and both signs of $\omega_c$ for $N_{\max} = 1, 2, 3, 4$. For $N_{\max} = 5, 6, 7, 8$, we certify $\det(D_1^T D_1) = c_{N_{\max}}$, the monomial identity at $\kappa \in \{0.37, 1.23, 2.71\}$ (relative error $< 10^{-20}$), and Sylvester positive definiteness at $\kappa = 1$ in native 128-bit Arb arithmetic. *(Open note: an analytic all-$N_{\max} \ge 9$ proof of $\det(D(\kappa)^\dagger D(\kappa) - I) \equiv c_{N_{\max}}\kappa^{2d_{\mathrm{odd}}}$ — and of the observed exact degeneracy $\operatorname{mult}(\lambda = \pm 2) = \lceil N_{\max}/2\rceil$ at $\kappa = \sqrt{N_{\max}+2}$, verified here for $N_{\max}=1,\dots,8$ — remains open.)*

### 1.2 Proof
**(Theorem 1A, Part 1):** Write $L = A_t^{-1} dA_t$ and $X = A_t^{-1}\partial_t A_t$. By the Maurer–Cartan structure equation, $dL = -L \wedge L$ and $\partial_t L = dX + [L, X]$. Taking the derivative and using graded cyclicity of the trace:
$$\partial_t \operatorname{Tr}(L^{\wedge 3}) = 3\operatorname{Tr}\!\big((\partial_t L)\wedge L^{\wedge 2}\big) = 3\operatorname{Tr}\!\big((dX + LX - XL)\wedge L^{\wedge 2}\big).$$
Since $\operatorname{Tr}(LX\wedge L^{\wedge 2} - XL\wedge L^{\wedge 2}) = 0$ by cyclicity (as $L$ is a 1-form and $X$ is a 0-form, moving $L$ past $XL^{\wedge 2}$ gives sign $(-1)^{1\cdot 2} = +1$), and $d\operatorname{Tr}(X L^{\wedge 2}) = \operatorname{Tr}(dX \wedge L^{\wedge 2}) + \operatorname{Tr}(X\,dL\wedge L - X L\wedge dL) = \operatorname{Tr}(dX \wedge L^{\wedge 2})$ (since $dL\wedge L = -L^{\wedge 3} = L\wedge dL$), we obtain $\partial_t\operatorname{Tr}(L^{\wedge 3}) = 3\,d\operatorname{Tr}(X L^{\wedge 2})$. Multiplying by $-1/(24\pi^2)$ gives $\partial_t\omega_3(A_t) = d\alpha_2(A_t)$. This identity is independently verified with exact rational residual `0` in `verify.py`.

**(Theorem 1A, Parts 2–3):** On the frequency caps $|\xi| = \Xi \to \infty$ at fixed $K$, $M_{\mathrm{mat}}^{-1} = -(i\xi)^{-1}(I - (H_{\mathrm{mat}} - \omega_{\mathrm{gap}})/(i\xi))^{-1} = O(\Xi^{-1})$ uniformly on $|\mathbf{k}| \le K$. Because $U_t^{-1}\partial_t U_t = \begin{pmatrix}0 & BM_{\mathrm{mat}}^{-1}\\ 0 & 0\end{pmatrix}$ and $V_t^{-1}\partial_t V_t = \begin{pmatrix}0 & 0\\ M_{\mathrm{mat}}^{-1}C & 0\end{pmatrix}$ are both $O(\Xi^{-1})$, and $\mathcal{D}_{\mathrm{em}} = -i\xi I_3 + N(\mathbf{k}) - \omega_{\mathrm{gap}} I_3 - BM_{\mathrm{mat}}^{-1}C = -i\xi(I_3 + O(\Xi^{-1}))$, we have $\|A_t^{-1}\partial_t A_t\| = O(\Xi^{-1})$ and $\|A_t^{-1}\partial_{k_j} A_t\| = O(\Xi^{-1})$ uniformly on $|\mathbf{k}| \le K$, so the 2-form cap component decays at least as $O(\Xi^{-3})$ (with cap area $\pi K^2$); for every fixed $K$, sending $\Xi \to \infty$ first kills both caps strictly! On the lateral cylinder $|\mathbf{k}| = K$ (after $\Xi \to \infty$), observe that $A_t^{-1}\partial_t A_t = V_t^{-1}\big[\operatorname{diag}(\mathcal{D}_{\mathrm{em}}^{-1}, M_{\mathrm{mat}}^{-1})\,(\partial_t U_t \operatorname{diag} V_t + \dots)\big]$ is strictly block off-diagonal up to $O(K^{-2\beta}/[(1+|\xi|)(K+|\xi|)])$ products:
- For the full-cutoff $5\times 5$ model ($\beta = 1$, $M_{\mathrm{mat}} = \omega_c\sigma_y - \omega I_2$ independent of $\mathbf{k}$), $\|B M_{\mathrm{mat}}^{-1}\|, \|M_{\mathrm{mat}}^{-1} C\| = O(K^{-1}(1+|\xi|)^{-1})$, $\|\partial_{k_\phi}(B M_{\mathrm{mat}}^{-1})\| = O(K^{-2}(1+|\xi|)^{-1})$ (since $F(k)$ is isotropic, $\partial_\phi F = 0$, while $\partial_{k_\phi} B$ vanishes for scalar $\sqrt{F} I_2$ except along the angular basis!), and $\|A_t^{-1}\partial_\xi A_t\| = O((1+|\xi|)^{-1})$. Thus the integrand of $d\xi\,d\phi$ is bounded by $C K^{-1}(1+|\xi|)^{-2}$ (in fact, even faster numerically due to rotational covariance: exact test on the $5\times 5$ model gives `max |alpha_2| * K = 2.449539e-12` at $K=100$ and `3.164427e-14` at $K=1000$, log-log slope `1.8888`, while cap magnitude at $\Xi=100\to 1000$ decays with slope `2.7856`!). Integrating over $\xi \in (-\infty, \infty)$ gives $O(K^{-1}) \to 0$ as $K \to \infty$.
- For pure hydrodynamic, Bohm–hydro, and odd-viscosity ($6\times 6$) models, $B, C$ are constant ($\beta = 0$), while the dispersive eigenvalues of $M_{\mathrm{mat}}(\mathbf{k})$ grow as $\Omega(K)$ (hydrodynamic: $\beta k$) or $\Omega(K^2)$ (Bohm–hydro and odd viscosity), so $\|M_{\mathrm{mat}}^{-1}\| = O((K + |\xi|)^{-1})$ (resp. $O((K^2 + |\xi|)^{-1})$) and $\|B M_{\mathrm{mat}}^{-1}\| = O((K + |\xi|)^{-1})$ — giving the *same* $O(K^{-1}(1+|\xi|)^{-2})$ integrable lateral bound (actually strictly faster $O(K^{-2})$ for Bohm–hydro and odd viscosity)!
- Applying Stokes' theorem on $[0, 1]\times\Omega_{K,\Xi}$ and taking $\lim_{K\to\infty}\lim_{\Xi\to\infty}$ yields $W_3[A_1] = W_3[A_0] = W_3[\mathcal{D}_{\mathrm{em}}] + W_3[M_{\mathrm{mat}}]$, completing Theorem 1A. $\square$

**(Theorem 1B):** In each shell $N = n_x + n_y$, $K_x$ changes $n_x$ by $\pm 1$ and $L_z = -i(a_x^\dagger a_y - a_y^\dagger a_x)$ changes $n_x$ by $\pm 1$ (and $n_y$ by $\mp 1$), so both strictly anticommute with $(-1)^{n_x}$. Counting states with even vs. odd $n_x$ in shell $N$ gives excess $+1$ for even $N$ and $0$ for odd $N$, summing to $\lfloor N_{\max}/2\rfloor + 1$ for $0 \le N \le N_{\max}$. Hence $d_{\mathrm{even}} - d_{\mathrm{odd}} = \lfloor N_{\max}/2\rfloor + 1$, giving $\dim\ker M_{\mathrm{mat}}^{(N_{\max})}(k\hat{\mathbf{x}}) \ge \lfloor N_{\max}/2\rfloor + 1$ for all $\kappa \in \mathbb{R}$ by rank-nullity. Adding $(E_x, B_z)$ to the even sector and $E_y$ to the odd sector preserves block off-diagonality of $H_{\mathrm{VM}}^{(N_{\max})}(k\hat{\mathbf{x}})$ (since $E_x$ couples to $|1,0\rangle$ which is odd, $E_y$ couples to $|0,1\rangle$ which is even, and $B_z$ couples to $E_y$ via $k_x$), adding $+1$ to the excess index. Since $S_z$ pairs $(E_x, E_y)$ and acts as $L_z$ on matter, it is strictly block off-diagonal in the parity splitting, so every zero-mode (which lies in $\ker D(\kappa)^\dagger \subset$ even sector) has zero $S_z$ expectation value.

For the closed-form sum $S(N_{\max})$, even shells $N = 2j$ contribute $\sum_{p=1}^j 2p = j(j+1)$ and odd shells $N = 2j-1$ contribute $\sum_{p=1}^j (2p-1) = j^2$. Summing $j=1,\dots,r$ gives $\sum_{j=1}^r (2j^2 + j) = \frac{r(r+1)(4r+5)}{6}$ for $N_{\max} = 2r$; adding shell $2r+1$ contributes $(r+1)^2$, yielding $\frac{(r+1)(r+2)(4r+3)}{6}$ for $N_{\max} = 2r+1$. Under $\sigma_{\min}(D(\kappa)) \ge 1$, no nonzero mode crosses $\omega_{\mathrm{gap}} \in (0, |\omega_c|)$, so $\operatorname{Tr}[P_<(0^+) L_z] = -\operatorname{sgn}(\omega_c) S(N_{\max})$ and $\operatorname{Tr}[P_<(\infty) L_z] = 0$ (since for $k \to \infty$, nonzero eigenstates are real-symmetric eigenvectors of $K_x$ up to $O(k^{-1})$ with zero $L_z$ expectation, and zero-modes lie strictly in the even sector with zero $L_z$ expectation). Finally, in the circular unnormalized polynomial basis $a_\pm = (a_x \mp i a_y)/\sqrt{2}$, $L_z + \kappa K_x$ is similar (by $SO(2)$ covariance, setting $k_+ = 1, k_- = \kappa^2$ and $u = \kappa^2/2$) to the integer matrix $M(u) = (n_+ - n_-) + (a_+^\dagger + a_-) + u(a_+ + a_-^\dagger)$, with $\det(M(u) - I) = (-1)^{d_{\mathrm{even}}} \det(D(\kappa)^\dagger D(\kappa) - I_{d_{\mathrm{odd}}})$. Exact symbolic/integer verification proves this equals $(-1)^{d_{\mathrm{even}}} c_{N_{\max}} (2u)^{d_{\mathrm{odd}}}$ for $N_{\max} = 1, 2, 3, 4$, and checking Sylvester positivity at $\kappa = 1$ proves $\sigma_{\min}(D(\kappa)) > 1$ for all $\kappa \in \mathbb{R}\setminus\{0\}$. $\square$

### 1.3 Certified Table (`data/thm1_hermite_vlasov.json`)

| $N_{\max}$ | $\dim M_{\mathrm{mat}}$ | $(d_{\mathrm{ev}}, d_{\mathrm{od}})$ | $\dim\ker \ge$ | $c_{N_{\max}} = \det(D_1^T D_1)$ | Monomial Identity | Sylvester PD ($\kappa=1$) | $\operatorname{mult}(\lambda=2)$ at $\sqrt{N_{\max}+2}$ | $C_{\mathrm{gap},1}^{\mathrm{full}}$ ($\omega_c > 0 / < 0$) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 3 | (2, 1) | 1 | 1 | **Symbolic** | Arb-certified | 1 | $0 / 0$ |
| 2 | 6 | (4, 2) | 2 | 3 | **Symbolic** | Arb-certified | 1 | $+2 / -2$ |
| 3 | 10 | (6, 4) | 2 | 9 | **Symbolic** | Arb-certified | 2 | $+6 / -6$ |
| 4 | 15 | (9, 6) | 3 | 135 | **Exact int (16 pts)** | Arb-certified | 2 | $+12 / -12$ |
| 5 | 21 | (12, 9) | 3 | 2025 | Arb (3 pts) | Arb-certified | 3 | $+21 / -21$ |
| 6 | 28 | (16, 12) | 4 | 212625 | Arb (3 pts) | Arb-certified | 3 | $+33 / -33$ |
| 7 | 36 | (20, 16) | 4 | 22325625 | Arb (3 pts) | Arb-certified | 4 | $+49 / -49$ |
| 8 | 45 | (25, 20) | 5 | 21097715625 | Arb (3 pts) | Arb-certified | 4 | $+69 / -69$ |

*(Note on `thm1_hermite_vlasov.json`: `cartan_transgression_residual = "0"`, `cutoff5_cap_decay_slope = 2.7856`, `cutoff5_lateral_decay_slope = 1.8888`, `S(N_max)` checked for `N_max = 1..30`, and `det(D_1^T D_1)` Arb-certified to relative error $< 10^{-34}$ for all $N_{\max}=1,\dots,8$.)*

---

## 2. Theorem 2: Unconditional Electromagnetic Vlasov–Bernstein Gap 1 Topology, Passivity/Kramers–Kronig, and Exact Gordeyev UV Series

### 2.1 Statement

**Theorem 2A (Causality, Kramers–Kronig Analyticity, and Strict Passivity).**  
For every $\mathbf{k} \in \mathbb{R}^2$ and every $\omega$ in the upper half-plane $\mathbb{C}_+ = \{\operatorname{Im}\omega > 0\}$, each of the following response tensors is holomorphic in $\omega$, approaches the vacuum/bound constant $\varepsilon_\infty I$ (or $\mu_0 I$) as $|\omega| \to \infty$ (hence obeys subtracted Kramers–Kronig relations at every fixed $\mathbf{k}$), and satisfies the strict passivity inequality $\mathcal{P}(\omega, \mathbf{k}) \equiv \frac{1}{2i}\big[\omega\overline{\overline{\varepsilon}}(\omega,\mathbf{k}) - (\omega\overline{\overline{\varepsilon}}(\omega,\mathbf{k}))^\dagger\big] \succeq 0$ (strictly $\succ 0$ for $\operatorname{Im}\omega > 0$):
1. Full spatial cutoff $\overline{\overline{\varepsilon}}^{\mathrm{cutoff}}(\omega,\mathbf{k}) = \varepsilon_\infty I + F(k)(\overline{\overline{\varepsilon}}_{\mathrm{loc}}(\omega) - \varepsilon_\infty I)$ with $F(k) = (1 + k^2/k_{\max}^2)^{-1} \in (0, 1]$ (and analogously Silveirinha's ferrite permeability $\mu_{\mathrm{nl}}(\omega, k) = \mu_0 + F(k)(\mu(\omega) - \mu_0)$, `arXiv:2508.12704` Eq. (27)).
2. Classical Maxwellian Vlasov–Bernstein tensor $\overline{\overline{\varepsilon}}^{\mathrm{VB,M}}(\omega,\mathbf{k})$.
3. 3D $T=0$ degenerate Fermi-gas Vlasov–Bernstein tensor $\overline{\overline{\varepsilon}}^{\mathrm{VB,F}}(\omega,\mathbf{k})$.
4. Hydrodynamic Drude tensor $\overline{\overline{\varepsilon}}^{\mathrm{HD}}(\omega,\mathbf{k})$ (passive for all $\gamma \ge 0$, $\beta \ge 0$).

**Theorem 2B (Unconditional Electromagnetic Gap 1 Invariant for Untruncated Vlasov–Bernstein).**  
For *every* $\omega_c \in \mathbb{R}\setminus\{0\}$, $\omega_p > 0$, $\varepsilon_\infty > 0$, $v_{\mathrm{th}} > 0$ (classical Maxwellian) or $v_F > 0$ (3D $T=0$ degenerate Fermi gas), and *every* collision rate $\gamma \ge 0$ such that Gap 1 remains open at $\omega_{\mathrm{gap},1}$, the Volovik–Silveirinha winding number of the exact $3\times 3$ TM electromagnetic inverse Green's function $\mathcal{D}_{\mathrm{em}}^{\mathrm{VB}}$ satisfies unconditionally:
$$W_3\!\left[\mathcal{D}_{\mathrm{em}}^{\mathrm{VB}};\, \omega_{\mathrm{gap},1}\right] = -\operatorname{sgn}(\omega_c).$$
*(Honest scope: this theorem unconditionally proves the electromagnetic Green's-function invariant $W_3[\mathcal{D}_{\mathrm{em}}^{\mathrm{VB}}]$, upgrading `#3074`'s single-point numerical value $-1.000000$ to all parameters and both distribution functions; it does **not** claim to resolve the full infinite-dimensional coupled kinetic operator invariant $C_{\mathrm{gap}}^{\mathrm{full}}$, whose uncoupled Vlasov matter sector remains divergent per `#3074` Conjecture 2.1.)*

**Theorem 2C (Exact Leading and Subleading Gordeyev UV Asymptotics).**  
For the classical Maxwellian Vlasov–Bernstein tensor at fixed $\omega \in \mathbb{C}_+$ ($\operatorname{Im}\omega > 0$) and $k \to \infty$ (with $\lambda = k^2 v_{\mathrm{th}}^2/\omega_c^2 \gg 1$), neglecting exponentially small cyclotron echoes $O(e^{-2\pi\operatorname{Im}\omega/|\omega_c|})$:
$$\chi_L(\omega, k) = \frac{\omega_p^2}{v_{\mathrm{th}}^2 k^2}\!\left(1 - i\sqrt{\frac{\pi}{2}}\,\frac{\omega}{v_{\mathrm{th}} k}\right) + O(k^{-4}),$$
$$\chi_T(\omega, k) = \frac{i\sqrt{\pi/2}\,\omega_p^2}{\omega v_{\mathrm{th}} k} - \frac{\omega_p^2}{v_{\mathrm{th}}^2 k^2} + O(k^{-3}),$$
$$\varepsilon_g(\omega, k) = -\frac{i\sqrt{\pi/2}\,\omega_p^2\omega_c}{2 v_{\mathrm{th}}^3 k^3} + \frac{\omega_p^2\omega\omega_c}{v_{\mathrm{th}}^4 k^4} + O(k^{-5}).$$

### 2.2 Proof
**(Theorem 2A):** For Part 1, $\omega\overline{\overline{\varepsilon}}^{\mathrm{cutoff}} = (1-F(k))\omega\varepsilon_\infty I + F(k)\omega\overline{\overline{\varepsilon}}_{\mathrm{loc}}(\omega)$ is a convex combination (since $F(k) \in (0, 1]$) of two strictly passive holomorphic tensors (for $\operatorname{Im}\omega > 0$, $\mathcal{P}_{\mathrm{vac}} = (\operatorname{Im}\omega)\varepsilon_\infty I \succ 0$ and the cold magnetized plasma has $\mathcal{P}_{\mathrm{loc}} \succ 0$ because its Hermitian auxiliary Hamiltonian has real spectrum for $\gamma = 0$ and spectrum in $\{\operatorname{Im}\omega \le 0\}$ for $\gamma > 0$). The exact same convex-combination argument holds for `arXiv:2508.12704` Eq. (27). For Parts 2–4, every term in the kinetic susceptibility is generated by a passive linearized kinetic operator $L_{\mathbf{k}} = \mathbf{k}\cdot\mathbf{v} + \omega_c L_z - i\gamma$ whose spectrum lies in $\{\operatorname{Im}\omega \le 0\}$; for $\tilde\omega = \omega + i\gamma$ with $\operatorname{Im}\omega = \xi > 0$, every cyclotron harmonic pole $\tilde\omega = n\omega_c$ lies strictly in the lower half-plane, and the positive-weight spectral representation $\omega\chi(\omega, \mathbf{k}) = \varepsilon_\infty\omega - \omega_p^2 \sum_n P_n(\mathbf{k}) (\tilde\omega - n\omega_c)^{-1}$ with $P_n(\mathbf{k}) \succeq 0$ (explicitly, outer products of $\big(n J_n(z)/z,\, i J_n'(z)\big)^T$ integrated against the positive weight $-\partial_E f_0 > 0$!) yields
$$\frac{\omega\overline{\overline{\varepsilon}} - (\omega\overline{\overline{\varepsilon}})^\dagger}{2i} = (\operatorname{Im}\omega)\varepsilon_\infty I + \omega_p^2 \sum_n \frac{\operatorname{Im}\omega + \gamma}{|\tilde\omega - n\omega_c|^2}\, P_n(\mathbf{k}) \succeq (\operatorname{Im}\omega)\varepsilon_\infty I \succ 0.$$
**Note:** Checking the $P_n$ outer product for the Maxwellian confirms $n^2 I_n/\lambda \ge 0$, $[(n^2/\lambda + 2\lambda)I_n - 2\lambda I_n'] \ge 0$, and positive semidefiniteness directly from the $v_\perp$-integral of $\big|\frac{n J_n(z)}{z} E_x + i J_n'(z) E_y\big|^2 \ge 0$.

**(Theorem 2B):** By invariance of $W_3[\mathcal{D}_{\mathrm{em}}^{\mathrm{VB}}; \omega_{\mathrm{gap}}]$ under shifting $\omega_{\mathrm{gap}}$ inside the open Gap 1 and under continuous variation of $\gamma \ge 0$, set $\gamma = 0$ and take $\omega_{\mathrm{gap}} = \delta > 0$ small ($\delta < |\omega_c|/2$). Define the convex homotopy
$$\overline{\overline{\varepsilon}}_t(\omega, \mathbf{k}) = (1-t)\,\overline{\overline{\varepsilon}}^{\mathrm{VB}}(\omega, \mathbf{k}) + t\,\overline{\overline{\varepsilon}}^{\mathrm{cutoff}}(\omega, \mathbf{k}), \qquad t \in [0, 1].$$
1. *No complex poles ($\xi \neq 0$):* By Theorem 2A, $\overline{\overline{\varepsilon}}_t(\delta + i\xi, \mathbf{k})$ is strictly passive for $\xi > 0$ (and strictly anti-passive for $\xi < 0$, by Schwarz reflection $\overline{\overline{\varepsilon}}(\omega^*, \mathbf{k}) = \overline{\overline{\varepsilon}}(\omega, \mathbf{k})^\dagger$). If $\mathcal{D}_{\mathrm{em}, t} v = 0$ with $v = (E_x, E_y, B_z)^T \neq 0$, taking $\operatorname{Im}(v^\dagger (-\mathcal{D}_{\mathrm{em}, t}) v) = 0$ yields $\mathbf{E}^\dagger \mathcal{P}_t(\delta + i\xi, \mathbf{k}) \mathbf{E} + \xi |B_z|^2 = 0$, impossible since $\mathcal{P}_t \succ 0$ and $\xi > 0$ (similarly for $\xi < 0$). Hence $\mathcal{D}_{\mathrm{em}, t}(\delta + i\xi, \mathbf{k})$ is invertible for *all* $t \in [0, 1]$, $\xi \neq 0$, and $\mathbf{k} \in \mathbb{R}^2$.
2. *No real-axis poles ($\xi = 0$):* By rotational covariance, set $\mathbf{k} = k\hat{\mathbf{x}}$ ($k \ge 0$). Then $\det(-\mathcal{D}_{\mathrm{em}, t}(\delta, k\hat{\mathbf{x}}))/\delta = Q_t(\delta, k) \equiv \varepsilon_{L,t}(\delta^2\varepsilon_{T,t} - k^2) - (\delta\varepsilon_{g,t})^2$. Using the exact telescoping Bessel identities (verified to $< 10^{-46}$ in `data/thm2_vb_topology_uv.json`)
   $$\sum_{n=1}^\infty \frac{2 e^{-\lambda} I_n(\lambda)}{\lambda} = \frac{1 - e^{-\lambda} I_0(\lambda)}{\lambda} \equiv A(\lambda) \in (0, 1], \qquad \sum_{n=1}^\infty 2 e^{-\lambda}[I_n'(\lambda) - I_n(\lambda)] = e^{-\lambda}[I_0(\lambda) - I_1(\lambda)] \equiv G(\lambda) \in (0, 1],$$
   and the strictly positive $n = 0$ term $B(\lambda) = 2\lambda e^{-\lambda}[I_0(\lambda) - I_1(\lambda)] \ge 0$, as $\delta \to 0^+$:
   $$\varepsilon_L^{\mathrm{VB}}(\delta, k) = \varepsilon_\infty + \frac{\omega_p^2}{\omega_c^2} A(\lambda) + O(\delta^2), \qquad \delta^2\varepsilon_T^{\mathrm{VB}}(\delta, k) = -\omega_p^2 B(\lambda) + O(\delta^2), \qquad \delta\varepsilon_g^{\mathrm{VB}}(\delta, k) = \frac{\omega_p^2}{\omega_c} G(\lambda) + O(\delta^2).$$
   For any $0 < \delta \le |\omega_c|/2$, the $O(\delta^2)$ remainders are bounded *uniformly* in all $k \in [0, \infty)$ using the Thomas–Reiche–Kuhn sum rule $B(\lambda) + \sum_{n\ge 1} 2[(n^2/\lambda + 2\lambda)I_n - 2\lambda I_n']e^{-\lambda} = 1$ (giving $\delta^2\varepsilon_{T,t} \le \delta^2[\varepsilon_\infty + \omega_p^2/(\omega_c^2 - \delta^2)]$, $\varepsilon_\infty \le \varepsilon_{L,t} \le \varepsilon_\infty + \omega_p^2/(\omega_c^2 - \delta^2)$, and $|\delta\varepsilon_g^{\mathrm{VB}}(\delta, k) - \delta\varepsilon_g^{\mathrm{VB}}(0, k)| \le \frac{2\omega_p^2\delta^2}{|\omega_c|(\omega_c^2 - \delta^2)}$). Picking $k_0 > 0$:
   - For $k \le k_0$, $G(\lambda) \ge G(\lambda_0) > 0$ (and for 3D $T=0$ Fermi gas, choosing $k_0 = |\omega_c|/v_F$ gives $z_0\sin\theta \le 1 < j_{0,1}$, so $J_0 J_1/z > 0$ strictly, giving $G_F(z_0) \ge 0.7335 > 0$!), and $F(k) \ge F(k_0) > 0$, so $-(\delta\varepsilon_{g,t})^2$ keeps $Q_t(\delta, k) < 0$ uniformly for sufficiently small $\delta > 0$.
   - For $k > k_0$, $-\varepsilon_{L,t} k^2 \le -\varepsilon_\infty k_0^2 < 0$ dominates $\delta^2\varepsilon_{T,t}$ while $-(\delta\varepsilon_{g,t})^2 \le 0$ regardless of the sign of $\varepsilon_{g,t}$ (so sign oscillations of $J_0 J_1$ in the 3D Fermi gas at large $k$ cannot break negativity!).
   For the benchmark parameters ($\omega_c = 0.6$, $\omega_p = 1$, $\varepsilon_\infty = 1$, $v_{\mathrm{th}} = 0.15$, $k_{\max} = 10$, $\delta = 0.05$, $k_0 = 1$), native 128-bit Arb certifies strictly negative upper bounds for *all* $t \in [0, 1]$ and *all* $k \in [0, \infty)$:
   $$Q_t(0.05, k) \le -2.198846935704362294009 \quad (k \le 1), \qquad Q_t(0.05, k) \le -0.9905069930069930069930 \quad (k > 1).$$
3. *Boundary vanishing:* As $|\xi| \to \infty$ at fixed $K$, $\overline{\overline{\varepsilon}}_t = \varepsilon_\infty I + O(|\xi|^{-2})$, so $\alpha_2(\mathcal{D}_{\mathrm{em}, t}) = O(|\xi|^{-3})$ vanishes on caps; as $K \to \infty$ at fixed $\xi$, $\chi_{L,t} = O(K^{-2})$, $\chi_{T,t} = O(K^{-1})$, $\varepsilon_{g,t} = O(K^{-2})$ (cutoff dominates $O(K^{-3})$ of VB), and $\mathcal{D}_{\mathrm{em}, t}^{-1} = O((K + |\xi|)^{-1})$, so the lateral boundary vanishes as $O(K^{-1}) \to 0$. Thus $W_3[\mathcal{D}_{\mathrm{em}}^{\mathrm{VB}}; \delta] = W_3[\mathcal{D}_{\mathrm{em}}^{\mathrm{cutoff}}; \delta] = -\operatorname{sgn}(\omega_c)$. $\square$

**(Theorem 2C):** From the Gordeyev integral $S(\lambda, \omega) = -i\int_0^\infty e^{i\omega t - \lambda(1-\cos\omega_c t)}\,dt$ ($\operatorname{Im}\omega > 0$), substitute $u = \sqrt{\lambda}\omega_c t = k v_{\mathrm{th}} t$:
- $\chi_L = \frac{\omega_p^2}{v_{\mathrm{th}}^2 k^2}(1 + \omega S)$, with $S = -\frac{i}{v_{\mathrm{th}} k}\int_0^\infty (1 + \frac{i\omega u}{v_{\mathrm{th}} k} + \cdots) e^{-u^2/2}\,du = -\frac{i\sqrt{\pi/2}}{v_{\mathrm{th}} k} + \frac{\omega}{v_{\mathrm{th}}^2 k^2} + O(k^{-3})$.
- $\chi_T = -\frac{\omega_p^2}{\omega}(-i)\int_0^\infty [\cos(\omega_c t) - \lambda\sin^2(\omega_c t) + 2\lambda(1 - \cos(\omega_c t))] e^{i\omega t - \lambda(1-\cos\omega_c t)}\,dt$; the $-u^2$ and $+u^2$ terms cancel at $O(1)$, yielding $I_T = -\frac{i\sqrt{\pi/2}}{v_{\mathrm{th}} k} + \frac{\omega}{v_{\mathrm{th}}^2 k^2} + O(k^{-3})$.
- $\varepsilon_g = -\frac{\omega_p^2}{\omega_c}\partial_\lambda S = -\frac{i\omega_p^2}{\omega_c}\int_0^\infty (1 - \cos\omega_c t) e^{i\omega t - \lambda(1-\cos\omega_c t)}\,dt$; using $1 - \cos(\omega_c t) = \frac{u^2}{2\lambda} + O(\lambda^{-2})$, $\int_0^\infty u^2 e^{-u^2/2}\,du = \sqrt{\pi/2}$, and $\int_0^\infty u^3 e^{-u^2/2}\,du = 2$ gives $\varepsilon_g = -\frac{i\sqrt{\pi/2}\,\omega_p^2\omega_c}{2 v_{\mathrm{th}}^3 k^3} + \frac{\omega_p^2\omega\omega_c}{v_{\mathrm{th}}^4 k^4} + O(k^{-5})$. $\square$

### 2.3 Certified Numerical Verification (`data/thm2_vb_topology_uv.json`)
At $\omega = 0.3 + 0.8i$, $\omega_c = 0.6$, $\omega_p = 1$, $v_{\mathrm{th}} = 0.15$:

| $k$ | $\chi_L / \chi_L^{(2)}$ | $\chi_T / \chi_T^{(2)}$ | $\varepsilon_g / \varepsilon_g^{(4)}$ |
| :---: | :---: | :---: | :---: |
| 50 | $0.99155 + 0.00646i$ | $1.00692 - 0.00432i$ | $1.01778 - 0.01500i$ |
| 100 | $0.99773 + 0.00185i$ | $1.00177 - 0.00107i$ | $1.00435 - 0.00344i$ |
| 200 | **$0.99941 + 0.00050i$** | **$1.00045 - 0.00027i$** | **$1.00108 - 0.00083i$** |

Passivity minimum eigenvalue across $(\operatorname{Re}\omega, \operatorname{Im}\omega, k)$ grid: `0.069257 > 0`.

---

## 3. Theorem 3: Ferrite Wedge Regularization (`arXiv:2508.12704`), Feibelman Passivity, and LDOS UV-Finiteness

### 3.1 Theorem 3A — Exact Ferrite Wedge Singularity Exponent (`arXiv:2508.12704`, DOI `10.1103/lrh6-7np9`)

Consider Silveirinha's right-angle air/magnetized-ferrite wedge bounded by metallic plates at $\varphi = 0, \pi$ (`arXiv:2508.12704`, Eqs. (1), (2), (E1)–(E13)), with $\mu_t = 1 + A\omega_m/(A^2 - \omega^2)$, $\mu_g = \omega\omega_m/(A^2 - \omega^2)$, and $A = \omega_0 - i\alpha\omega$ ($\omega_0, \omega_m > 0$, $\alpha \ge 0$).

1. **Exact transfer-matrix verification:** Solving $\partial_\varphi (g, h)^T = \mathcal{A}(g, h)^T$ (where $\operatorname{Tr}\mathcal{A} = 0$, $\det\mathcal{A} = \nu^2$) via Cayley–Hamilton reproduces `arXiv:2508.12704` Eq. (E8) identically (`0` symbolic residual, $\det T_F \equiv 1$), and $(T_F T_{\mathrm{air}})_{12} = 0$ reproduces Eq. (E9) identically:
   $$\cot\!\left(\frac{\pi\nu}{2}\right) = \frac{-i\mu_g}{\mu_t^2 - \mu_g^2 + \mu_t} \qquad \text{or} \qquad \sin\!\left(\frac{\pi\nu}{2}\right) = 0.$$
2. **Closed-form exponential formula & strict lossy singularity theorem:** Solving for $e^{i\pi\nu} = (\text{rhs} + i)/(\text{rhs} - i)$ yields the exact rational formula
   $$e^{i\pi\nu(\omega; \alpha)} = -\frac{(A + \omega + \omega_m)(2\omega - 2A - \omega_m)}{(\omega - A - \omega_m)(2\omega + 2A + \omega_m)},$$
   whose imaginary part has the **strictly positive single-monomial numerator**:
   $$\operatorname{Im} e^{i\pi\nu(\omega; \alpha)} = \frac{2\alpha\,\omega^2\omega_m(4\omega_0 + 3\omega_m)}{\big|(\omega - A - \omega_m)(2\omega + 2A + \omega_m)\big|^2} > 0 \qquad \forall\,\alpha, \omega, \omega_0, \omega_m > 0.$$
   *Immediate consequences:*
   - For **every** finite loss $\alpha > 0$ and $\omega > 0$, $\arg(e^{i\pi\nu}) \in (0, \pi)$, so the principal exponent satisfies $\operatorname{Re}\nu(\omega; \alpha) \in (0, 1)$ strictly. Hence the local magnetic field $|H(\rho)| \sim \rho^{\operatorname{Re}\nu - 1} \to \infty$ remains unbounded at the vertex regardless of how strong $\alpha > 0$ is.
   - Inside the unidirectional window $\omega \in (\omega_0 + \omega_m/2, \omega_0 + \omega_m)$, at $\alpha = 0$, $e^{i\pi\nu(\omega;0)} > 0$ strictly, so $\operatorname{Re}\nu(\omega; 0) = 0$ identically (non-square-integrable $|H|^2\rho \sim \rho^{-1}$!). As $\alpha \to 0^+$,
     $$\operatorname{Re}\nu(\omega; \alpha) = \frac{2\alpha\,\omega^2\omega_m(4\omega_0 + 3\omega_m)}{\pi(2\omega - 2\omega_0 - \omega_m)(\omega_0 + \omega_m - \omega)(\omega + \omega_0 + \omega_m)(2\omega + 2\omega_0 + \omega_m)} + O(\alpha^3),$$
     evaluating at $(\omega_0, \omega_m, \omega) = (1/2, 1, 5/4)$ to the exact coefficient $(1000/99)/\pi$. By Eq. (E11), the Hermitian-conjugate gain partner has $\operatorname{Re}\nu(\omega; -\alpha) = -\operatorname{Re}\nu(\omega; \alpha) \in (-1, 0)$ (strictly non-square-integrable!), and the mixed Poynting vector scales as $\mathbf{S}_n \sim \mathbf{E}_n \times \mathbf{H}_{c,n}^* \sim \rho^{-1}$ (non-integrable for *all* $\alpha > 0$).
3. **Nonlocal regularization (`arXiv:2508.12704` Eqs. (26)–(27)):** Under the spatial-averaging kernel $F(k) = (1 + k^2/k_{\max}^2)^{-1}$, the magnetization obeys the elliptic Helmholtz equation $(1 - k_{\max}^{-2}\nabla^2)\mathbf{M} = \chi_m^{\mathrm{loc}}\mathbf{H}$ with Dirichlet BC $\mathbf{M} = \mathbf{0}$ at the ferrite interface. By elliptic $H^2$ regularity gain, $\mathbf{M}$ is smoother than $\mathbf{H}$ near the vertex; dropping $\mathbf{M}$ in the wave equation leaves $\nabla^2 E_z \approx 0$ with interface continuity of $\hat{\boldsymbol{\rho}}\cdot(\nabla\times\mathbf{E})$ (independent of $\mu_t, \mu_g$), forcing $\nu \in \mathbb{Z}_{>0}$ and removing all non-integrable field and heat-current singularities.

Certified Arb sample at $\omega_0 = 0.5, \omega_m = 1.0$ (unidirectional window $[1.0, 1.5]$, from `data/thm3_wedge_feibelman_ldos.json`):

| $\omega$ | $\alpha = 0$ ($\operatorname{Re}\nu$) | $\alpha = 0.01$ ($\operatorname{Re}\nu$) | $\alpha = 0.1$ ($\operatorname{Re}\nu$) | $\alpha = 0.5$ ($\operatorname{Re}\nu$) |
| :---: | :---: | :---: | :---: | :---: |
| 0.90 (outside) | $1$ | $0.976517$ | $0.817266$ | $0.789464$ |
| 1.15 (inside) | **$0$** | **$0.035132$** | $0.312456$ | $0.759894$ |
| 1.25 (inside) | **$0$** | **$0.032126$** | $0.298374$ | $0.772872$ |
| 1.40 (inside) | **$0$** | **$0.055732$** | $0.412928$ | $0.804527$ |
| 1.60 (outside) | $1$ | $0.958301$ | $0.763909$ | $0.849375$ |

*(Every row in `data/thm3_wedge_feibelman_ldos.json` carries a rigorously outward-rounded 22-digit Arb interval enclosure.)*

### 3.2 Theorem 3B — Feibelman Surface-Response Matching and Passivity Caveat (`arXiv:2503.00519`, `Christensen.tex`)

Solving the exact quasistatic boundary conditions for a vacuum ($y > 0$, $\varepsilon = 1$) / hydrodynamic plasma ($y < 0$, $\varepsilon_p = 1 - \omega_p^2/[\omega(\omega+i\gamma)]$, $\kappa = \sqrt{k_\parallel^2 + (\omega_p^2 - \omega(\omega+i\gamma))/\beta^2}$, hard-wall ABC $J_y(0^-) = 0$) yields
$$r_p^{\mathrm{HD}}(\omega, k_\parallel) = \frac{(\varepsilon_p - 1)(\kappa - k_\parallel)}{(\varepsilon_p + 1)\kappa - (\varepsilon_p - 1)k_\parallel}, \qquad r_p^{\mathrm{Feib}}(\omega, k_\parallel)\big|_{d_\parallel=0} = \frac{\varepsilon_p - 1 + d_\perp k_\parallel(\varepsilon_p - 1)}{\varepsilon_p + 1 - d_\perp k_\parallel(\varepsilon_p - 1)}.$$
Matching to $O(k_\parallel)$ gives exact identity $d_\perp^{\mathrm{HD}}(\omega) = -1/\kappa(\omega, 0) = -\beta/\sqrt{\omega_p^2 - \omega(\omega+i\gamma)}$ (`verify.py` exact symbolic check `0`). At $\gamma = 0$, $\llbracket\varepsilon^{-1}\rrbracket = 1 - \varepsilon_p^{-1} = \omega_p^2/(\omega_p^2 - \omega^2)$, so
$$\omega d_\perp^{\mathrm{HD}}(\omega)\llbracket\varepsilon^{-1}\rrbracket = -\frac{\omega\beta\omega_p^2}{(\omega_p^2 - \omega^2)^{3/2}}.$$
Although the *total* hydrodynamic reflection coefficient satisfies global passivity $\operatorname{Im} r_p^{\mathrm{HD}}(\omega, k_\parallel) > 0$ for all real $\omega > 0, k_\parallel > 0$, the *isolated* surface-parameter quantity $\operatorname{Im}(\omega d_\perp^{\mathrm{HD}}\llbracket\varepsilon^{-1}\rrbracket)$ **changes sign** across $\operatorname{Re}\omega = \omega_p$ for $\omega \in \mathbb{C}_+$ (certified in Arb at $\operatorname{Im}\omega = 0.1\,\omega_p$, $\omega_p = \beta = 1$):
- $\operatorname{Re}\omega = 0.2$: $\operatorname{Im} \in [-0.11725928, -0.11725927] < 0$;
- $\operatorname{Re}\omega = 0.5$: $\operatorname{Im} \in [-0.29140482, -0.29140481] < 0$;
- $\operatorname{Re}\omega = 0.9$: $\operatorname{Im} \in [-6.06989187, -6.06989186] < 0$;
- $\operatorname{Re}\omega = 1.2$: $\operatorname{Im} \in [+2.70849344, +2.70849345] > 0$;
- $\operatorname{Re}\omega = 2.0$: $\operatorname{Im} \in [+0.37793261, +0.37793262] > 0$.

This clarifies `arXiv:2503.00519` (`Christensen.tex` line 204): the single-parameter inequality $\operatorname{Im}(\omega d_\perp\llbracket\varepsilon^{-1}\rrbracket) \ge 0$ governs *excess* surface-localized dissipation (e.g., surface-enabled Landau damping) and cannot be imposed on the isolated $d_\perp^{\mathrm{HD}}$ of a lossless hard-wall hydrodynamic bulk without including the compensating $O(d_\perp)$ bulk-energy shift (the charge centroid sits at $\operatorname{Re} d_\perp^{\mathrm{HD}} < 0$, shifting lossy current away from the surface for $\omega < \omega_p$).

### 3.3 Theorem 3C — Near-Field LDOS Sommerfeld UV-Scaling Hierarchy

For a vertical dipole at distance $z > 0$ above a planar half-space, the quasistatic LDOS enhancement scales as $\mathcal{I}(z) = \int_0^\infty k_\parallel^2 e^{-2 k_\parallel z}\operatorname{Im} r_p(\omega, k_\parallel)\,dk_\parallel$. Exact $k_\parallel \to \infty$ asymptotics yield:
- **Local Drude:** $\operatorname{Im} r_p = \text{const} \implies \mathcal{I}(z) = \operatorname{Im} r_{\mathrm{loc}} / (4 z^3) \sim z^{-3}$.
- **Hydrodynamic hard-wall:** $\operatorname{Im} r_p^{\mathrm{HD}} \sim \operatorname{Im}\varepsilon_p / (4\beta^2 k_\parallel^2)$ (Arb-certified ratio at $k_\parallel = 5000$: `1.00001244074277095938`) $\implies \mathcal{I}(z) \sim \operatorname{Im}\varepsilon_p / (8\beta^2 z) \sim z^{-1}$.
- **Full cutoff $F(k) = (1 + k^2\ell^2)^{-1}$:** $\operatorname{Im} r_p \sim O(k_\parallel^{-2}) \implies \mathcal{I}(z) \sim z^{-1}$.
- **Quantum Bohm–hydro ($\beta^2 k^2 + q_{\mathrm{rec}}^2 k^4$):** $\operatorname{Im} r_p = O(k_\parallel^{-4}) \implies \mathcal{I}(0^+) < \infty$ strictly!
- **Gaussian spatial averaging $F(k) = e^{-k^2\ell^2}$:** $\operatorname{Im} r_p = O(e^{-k_\parallel^2\ell^2}) \implies \mathcal{I}(0^+) < \infty$ strictly!
*(And 3D Lindhard–RPA gives $\operatorname{Im}\varepsilon \propto k_\parallel^{-3} \implies \mathcal{I}(z) \sim \ln(1/z)$.)*

Certified quadrature values at $\omega = 0.5$, $\gamma = 0.05$, $\beta = \ell = 0.05$, $q_{\mathrm{rec}} = 0.02$ (`data/thm3_wedge_feibelman_ldos.json`):

| Model | $z = 0.1$ | $z = 0.02$ | $z = 0.005$ | $z = 0$ (contact) | UV Scaling ($z \to 0^+$) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Local Drude | 49.505 | 6188.1 | 396039.6 | $+\infty$ | $z^{-3}$ |
| Hydrodynamic | 481.12 | 3216.7 | 7345.2 | $+\infty$ (43553.6 at $z=5\times 10^{-4}$) | $z^{-1}$ |
| Full cutoff | 443.07 | 11077.4 | 26456.7 | $+\infty$ | $z^{-1}$ |
| Bohm–hydro | 2.5724 | 4.8641 | 5.5419 | **5.7938** | **Finite** |
| Gaussian cutoff | 367.66 | 4959.4 | 8302.2 | **9883.3** | **Finite** |

---

## 4. Theorem 4: Krawczyk/Arb-Certified Gap 2 EP Rings and All-Loss Gap 1 Stability

In the lossy $5\times 5$ magnetized plasma ($k_{\max} \gg \omega_p^*/c$), the bulk quintic dispersion polynomial $P(\omega; K^2, \gamma, \omega_c) = \omega(\omega^2 - K^2)[(\omega + i\gamma)^2 - \omega_c^2] - (2\omega^2 - K^2)(\omega + i\gamma) + \omega = 0$ is strictly linear in $K^2 = k^2$: $P = A(\omega) + K^2 B(\omega)$. Thus the exceptional-point condition $P = \partial_\omega P = 0$ reduces identically to the 3-equation real system
$$F(\omega_r, \omega_i, \gamma) = \big(\operatorname{Re} Q,\; \operatorname{Im} Q,\; \operatorname{Im}(-A/B)\big)^T = 0, \qquad Q \equiv A'(\omega)B(\omega) - A(\omega)B'(\omega),$$
subject to $K_{\mathrm{EP}}^2 = \operatorname{Re}(-A/B) > 0$ and $\gamma_{\mathrm{EP}} > 0$. At $\omega_c = 0$, $(\omega, \gamma) = (e^{-i\pi/6}, 1)$ is verified symbolically to satisfy $Q = 0$ identically (`0` residual). For 7 rational values of $\omega_c/\omega_p^*$, we apply the rigorous 3-variable **Krawczyk interval operator** in 128-bit Arb on boxes $X$ of radius $\rho = 10^{-18}$, verifying $\|I_3 - Y J(X)\|_\infty \equiv \alpha_K < 10^{-13}$ and $\|Y F(x_0)\|_\infty + \alpha_K \rho < \rho$, which rigorously proves **existence and local uniqueness** of each EP ring inside the quoted intervals (`data/thm4_ep_ring_certs.json`):

| $\omega_c/\omega_p^*$ | $\gamma_{\mathrm{EP}}/\omega_p^*$ (certified interval) | $k_{\mathrm{EP}}$ (certified interval) | $\omega_{\mathrm{EP}}/\omega_p^*$ (midpoint) | $\alpha_K$ upper | $k_{\mathrm{EP}}/\sqrt{2\omega_c}$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 1/20 | $[1.00112474956238588260, \dots 8460]$ | $[0.30899163224345596, \dots 7426]$ | $0.88178098 - 0.47690251i$ | $9.82\times 10^{-14}$ | 0.977117 |
| 1/10 | $[1.00400578052077231756, \dots 9561]$ | $[0.42851375529757639, \dots 6935]$ | $0.90006634 - 0.45766600i$ | $1.50\times 10^{-14}$ | 0.958186 |
| 1/5 | $[1.01240095133531305768, \dots 9678]$ | $[0.58846004490622552, \dots 5743]$ | $0.94278448 - 0.43020584i$ | $2.96\times 10^{-15}$ | 0.930437 |
| 2/5 | $[1.02855118747012152030, \dots 2297]$ | $[0.80890403106417013, \dots 0243]$ | $1.04396345 - 0.40762356i$ | $8.58\times 10^{-16}$ | 0.904382 |
| 3/5 | $[1.03709581452426125784, \dots 9841]$ | $[0.98925479660975510, \dots 5178]$ | $1.16055806 - 0.40772775i$ | $4.94\times 10^{-16}$ | 0.903062 |
| 4/5 | $[1.03905178642620919669, \dots 8687]$ | $[1.15943323887300431, \dots 4375]$ | $1.29161093 - 0.41658632i$ | $3.49\times 10^{-16}$ | 0.916612 |
| 1/1 | $[1.03730023629665477314, \dots 5136]$ | $[1.32866339783496794, \dots 8004]$ | $1.43551144 - 0.42770621i$ | $2.68\times 10^{-16}$ | 0.939507 |

For Gap 1 at $k = 0$, the exact root $\operatorname{Re}\omega_{+1}(0; \gamma) = \frac{1}{2}(\operatorname{Re}\sqrt{(\omega_c + i\gamma)^2 + 4\omega_p^{*2}} - \omega_c) > 0$ is verified analytically for all $\gamma > 0$ and Arb-certified at $\omega_c = 0.6$ across $\gamma \in \{0.1, 0.5, 1, 5, 50\}$ (from $0.74293$ down to $0.00024025 > 0$).

---

## 5. Primary-Source LaTeX and Equation Audit (`data/primary_audit.json`)

Every finding below is verified byte-for-byte against the extracted open-access arXiv source files (`verify.py` enforces all snippet assertions and exact symbolic equation checks):

### 5.1 Ten Byte-Verified Primary-Source Typos / Errors
| Source | File & Line | Verified Text Fragment | Issue |
| :--- | :--- | :--- | :--- |
| `arXiv:2503.00519` | `Mortensen.tex:20` | `\mathscr{F}(t,\boldsymbol{r}')` | Time argument typo in Eq. (1) Volterra convolution: should be $\mathscr{F}(t',\boldsymbol{r}')$. |
| `arXiv:2503.00519` | `Christensen.tex:47` | `\llbracket \mathbf{D}_\perp\rrbracket` | Subscript typo: should be $\llbracket \mathbf{D}_\parallel\rrbracket$ (cf. Eq. (2) line 43). |
| `arXiv:2503.00519` | `Christensen.tex:56` | `\partial_y J_y(x)` | Derivative typo in Fig. 1(a) caption: should be $\partial_x J_y(x)$ (cf. Eq. (1) line 29). |
| `arXiv:2503.00519` | `Christensen.tex:63` | `r_{\textit{p}}/r_{\textit{p}}` | Ratio typo in Fig. 1(e,f) caption: should be $r_p/r_s$. |
| `arXiv:2503.00519` | `Christensen.tex:102` | `I \omega d_\parallel` | Capitalization typo in Eq. (3): should be imaginary unit $i\omega d_\parallel$. |
| `arXiv:2503.00519` | `Christensen.tex:162` | `spills out above the plasma frequency ($\Re d_\perp < 0$)` | Sign typo: spill-out above plasma frequency should read $\operatorname{Re} d_\perp > 0$. |
| `arXiv:2110.10768` | `Chern.tex:137` | `\gamma =-e/\mu m^{\ast }` | Sign typo: damping rate is $\gamma = +e/(\mu m^*) > 0$ for positive $e, \mu, m^*$. |
| `arXiv:2110.10768` | `Chern.tex:352` | `\omega ^{2}+2\beta ^{2}\chi` | Missing $k^2$ factor (dimensionally inconsistent): exact $\partial_\omega(\omega\varepsilon_{g,\mathrm{nl}})$ contains $\omega^2 + 2\beta^2 k^2\chi$. |
| `arXiv:2110.10768` | `Chern.tex:413` | `k_{\max }=\frac{\beta }{\omega }` | Inverted formula in Table I: should be $k_{\max} = \omega/\beta$ (cf. line 192). |
| `arXiv:2110.10768` | `Chern.tex:416` | `C_{2}=-1-\text{sgn}(\omega _{_{c}})` | Missing $\operatorname{sgn}(\omega_c)$ on leading $-1$ (and on $C_1 = +1$ in line 415; cf. line 386). |

### 5.2 Five Exact Primary-Source Equation Checks (Zero Discrepancy)
1. `arXiv:2503.00519` `Khurgin.tex:36,43`: Lindhard small-$q$ expansion yields $-(3/5)q^2$ identically.
2. `arXiv:2508.12704` Eqs. (1b), (2), (27), (E8), (E9): all verified with `0` symbolic residual.
3. `arXiv:2410.09906` Appendix A Eqs. (A2b)–(A2c): exact eigenvalue match to the $5\times 5$ full-cutoff Hamiltonian (noting $\omega^2 = F + \frac{k^2+\omega_c^2}{2} \pm \sqrt{\frac{(k^2-\omega_c^2)^2}{4} + F\omega_c^2}$).
4. `arXiv:1911.01463` line 116: hydrodynamic bulk dispersion quartic is exact up to the nonzero overall factor $k_0^2\varepsilon_\infty$.
5. `arXiv:2110.10768` `Chern.tex:155`: $\operatorname{adj}(\lambda I + \mathbf{c}\times I) = \lambda(\lambda I - \mathbf{c}\times I) + \mathbf{c}\mathbf{c}$ verified with `0` symbolic residual.

---

## 6. Summary of Open Parts (Honest Scope)
- **Full coupled infinite-dimensional kinetic invariant $C_{\mathrm{gap}}^{\mathrm{full}}$:** Theorem 2B proves $W_3[\mathcal{D}_{\mathrm{em}}^{\mathrm{VB}}; \omega_{\mathrm{gap},1}] = -\operatorname{sgn}(\omega_c)$ unconditionally, but the uncoupled untruncated Vlasov matter sector retains non-vanishing interband Berry curvature (as shown in `#3074`), so defining a non-divergent full coupled kinetic Chern number remains open.
- **Analytic all-$N_{\max} \ge 9$ proof of $\det(D(\kappa)^\dagger D(\kappa) - I_{d_{\mathrm{odd}}}) \equiv c_{N_{\max}}\kappa^{2 d_{\mathrm{odd}}}$ and $\operatorname{mult}(\lambda = \pm 2) = \lceil N_{\max}/2\rceil$ at $\kappa = \sqrt{N_{\max}+2}$:** Proved symbolically for $N_{\max}=1,2,3,4$ and Arb-certified for $N_{\max}=1,\dots,8$; the general algebraic proof for all $N_{\max} \ge 9$ remains open.
- **Non-Hermitian bulk–edge correspondence in general passive lossy media:** As noted in `arXiv:2508.12704` Sec. IV.B–V, closing mixed-Poynting streamlines rules out sinks/sources in closed passive cavities, but a general non-Hermitian bulk–edge theorem for arbitrary passive boundaries remains open.
