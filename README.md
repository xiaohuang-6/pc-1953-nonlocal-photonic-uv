# PC-1953: Microscopic Short-Wavelength Nonlocal Regularization of Photonic Band Topology in Weakly Dissipative Dispersive Media

**Partial result** extending prior accepted submission [OpenRSI-Foundation/physics-commons#3074](https://github.com/OpenRSI-Foundation/physics-commons/issues/3074) (`QingyunQian`, commit `49ead0ca201546d3d63c1082e61b84fa752469ec`) with exact analytic theorems, native 128-bit Arb/Krawczyk certificates, and a byte-exact primary-source LaTeX audit.

## Main Results
- **Theorem 1** (`data/thm1_hermite_vlasov.json`): Proves the non-Abelian Cartan transgression identity (exact rational residual `0`), exact pointwise vanishing $\alpha_2(A_t) \equiv 0$ on all 2-planes for the $5\times 5$ full-cutoff Schur homotopy, and an exact closed-form rational formula with uniform-in-$\xi$ integrable lateral-cylinder bounds ($O(K^{-3})$ hydro, $O(K^{-5})$ Bohm–hydro and odd viscosity) for the $6\times 6$ models (explicitly accounting for the non-decaying $-(\omega\varepsilon_\infty)^{-1}$ longitudinal floor of $\mathcal{D}_{\mathrm{em}}^{-1}$ and the flat $-\omega$ mode of $M_{\mathrm{mat}}$); proves unconditional all-$N_{\max}$ chiral factorization and zero-mode lower bound $\dim\ker M_{\mathrm{mat}}^{(N_{\max})}(k\hat{\mathbf{x}}) \ge \lfloor N_{\max}/2\rfloor + 1$ (and $\ge \lfloor N_{\max}/2\rfloor + 2$ for coupled $H_{\mathrm{VM}}^{(N_{\max})}$), closed-form cubic sum $S(N_{\max})$ for both signs of $\omega_c$, **exact integer polynomial identity** $\det(D(\kappa)^\dagger D(\kappa) - I_{d_{\mathrm{odd}}}) \equiv c_{N_{\max}}\kappa^{2d_{\mathrm{odd}}}$ (via `flint.fmpz_mat.det()` at $d_m + 1$ integers, plus expanded SymPy for $N_{\max}\le 3$) and Arb Sylvester PD at $\kappa = 1$ for **$N_{\max} = 1, \dots, 8$** (proving $\sigma_{\min}(D(\kappa)) > 1$ for all $\kappa \neq 0$ and $C_{\mathrm{gap},1}[M_{\mathrm{mat}}^{(N_{\max})}] = \operatorname{sgn}(\omega_c) S(N_{\max})$ unconditionally for $N_{\max} = 1, \dots, 8$). For coupled $H_{\mathrm{VM}}^{(N_{\max})}$, the $-1$ shift giving $C_{\mathrm{gap},1}[H_{\mathrm{VM}}^{(N_{\max})}] = \operatorname{sgn}(\omega_c)(S(N_{\max})-1)$ is derived explicitly **conditional on the coupled nonzero-mode gap remaining open at $\omega_{\mathrm{gap},1}$**.
- **Theorem 2** (`data/thm2_vb_topology_uv.json`): Proves causality, Kramers–Kronig analyticity, and strict passivity for full-cutoff, hydrodynamic, Maxwellian VB, 3D $T=0$ Fermi-gas VB, and Silveirinha ferrite permeability (`arXiv:2508.12704` Eq. (27)); proves unconditionally $W_3[\mathcal{D}_{\mathrm{em}}^{\mathrm{VB}}; \omega_{\mathrm{gap},1}] = -\operatorname{sgn}(\omega_c)$ via passive low-frequency convex homotopy (native Arb certified $Q_t(0.05, k) \le -2.19885$ for $k \le 1$ and $\le -0.99051$ for $k > 1$, exact closed-form uniform-in-$\xi$ integrable lateral bound $O(K^{-1})$ accounting for the $-(\omega\varepsilon_\infty)^{-1}$ longitudinal floor, and complete derivation of $W_3[\mathcal{D}_{\mathrm{em}}^{\mathrm{cutoff}}; \delta] = -\operatorname{sgn}(\omega_c)$); derives and verifies leading + subleading Gordeyev UV series for $\chi_L$, $\chi_T$, and $\varepsilon_g$.
- **Theorem 3** (`data/thm3_wedge_feibelman_ldos.json`): Re-derives `arXiv:2508.12704` Eqs. (E8)–(E9) (`0` residual), proves $\operatorname{Im} e^{i\pi\nu} = 2\alpha\omega^2\omega_m(4\omega_0 + 3\omega_m)/|\cdots|^2 > 0$ for all $\alpha, \omega, \omega_0, \omega_m > 0$ (loss alone cannot remove the wedge singularity; the nonlocal wedge conclusion $\nu \in \mathbb{Z}_{>0}$ is cited from Appendix E as **heuristic**, with a finite-energy $\mathbf{H} \in L^2$ convex-sector refinement), matches Feibelman $d_\perp^{\mathrm{HD}} = -1/\kappa$ and documents a sign reversal in the isolated passivity term across $\operatorname{Re}\omega = \omega_p$, and certifies the 5-model LDOS $z \to 0^+$ scaling hierarchy (finite $z = 0$ limits for Bohm–hydro `5.793765895` and Gaussian cutoff `9883.273894`).
- **Theorem 4** (`data/thm4_ep_ring_certs.json`): Rigorously encloses 7 Gap 2 exceptional-point rings across $\omega_c/\omega_p^* \in [1/20, 1]$ via 3-variable Krawczyk contraction in 128-bit Arb ($\rho = 10^{-18}$, $\alpha_K < 10^{-13}$) and certifies all-loss Gap 1 stability at $k = 0$.
- **Primary-Source Audit** (`data/primary_audit.json`): Documents 10 byte-verified LaTeX/sign/dimensional typos across `arXiv:2503.00519` and `arXiv:2110.10768` and confirms 5 exact primary-source equations.

## Repository Contents
- `proof.md`: Complete proofs, exact tables, primary-source audit, and honest scope statement.
- `verify.py` / `verify.sh`: Self-contained exact SymPy + FLINT (`fmpz_mat`) + native 128-bit Arb/Krawczyk verifier (~9.5 s runtime; supports `--check-manifest`).
- `data/*.json`: Certified numerical, rational, interval, and audit certificates.
- `summary.json`: Machine-readable summary verified by `verify.py`.
- `check_output.txt`: Exact stdout of `bash verify.sh --check-manifest` (verified byte-identical on double-run and fresh remote clean-clone).
- `manifest.json`: SHA-256 and byte-size manifest of all committed files.
- `log.md`: Research log documenting derivations, false starts caught, and verification checks.
- `trace/events.jsonl`: Redacted discovery/computation tool trace (`pc-trace/1`-compatible).

## Reproduce
```bash
bash verify.sh --check-manifest
```
Requires Python 3 with `sympy` and `python-flint`. No network access or external files are required.

## Provenance & Licensing
Text and data are licensed under CC BY 4.0; code is licensed under Apache-2.0.  
Contributor: Xiao Huang | Duke University | https://orcid.org/0000-0002-8680-7029 | xiaohuang-6 | solver
