# Quaternionic Reduction, Chiral Curvature Rectification, the Hörmander Escape Trichotomy, and the Coherent Quantum Zeno Curvature Deficit for Driven Lindblad Semigroups

**Canonical Paper Record:** [`ARR-2026-6CP940BKE88ET8R2`](https://airr.science/papers/ARR-2026-6CP940BKE88ET8R2/) (v1, `math-ph`)
**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

This repository contains the complete, zero-floating-point, machine-checked verification suite, standalone Lean 4.36.0 formalization, reproducible vector figure generator, and LaTeX source for **ARR-2026-6CP940BKE88ET8R2**.

## Summary of Main Results

1. **Universal Coherent Lie-Derivative Identity & Four-Regime Hörmander Escape Trichotomy (Theorem 3.1):**
   For any finite-dimensional GKSL generator $\mathcal{L} = \delta_H + \mathcal{L}_0$ with $\delta_H(X) = i[H,X]$, the carré du champ is invariant ($\Gamma_{\mathcal{L}} = \Gamma_{\mathcal{L}_0}$), while $\Gamma_2^{\mathrm{coh}} = \frac{1}{2}\mathcal{L}_{\delta_H}\Gamma_{\mathcal{L}_0}$. The complete gradient estimate and tracial $L^2$-Poincaré inequality $\lambda \ge \kappa$ hold without detailed balance, and the coherent response obeys a sharp four-regime Hörmander trichotomy (Regime 0 immunity, Regime I internal linear collapse, Regime II hypoelliptic quadratic collapse with conical $-|h|$ cusp, and Regime III instantaneous $-\infty$ escape).
2. **Exact Quaternionic $\mathrm{Herm}_3(\mathbb{H})$ Reduction & Universal AM–GM Chiral Curvature Rectification Bound $\le 2$ (Theorem 4.1):**
   Every 6-parameter driven Pauli semigroup commutes with Kramers involution $K=(i\sigma_y)\circ\mathrm{conj}$, reducing the $6\times 6$ Choi pencil to $\mathrm{Herm}_3(\mathbb{H})$ with $\det_{\mathbb{C}}(G_2-\kappa G_1) = [\det_{\mathrm{Moore}}(G_2-\kappa G_1)]^2$, exact helicity splitting $-128(\gamma_x-\gamma_y)(\gamma_y-\gamma_z)(\gamma_z-\gamma_x)h_x h_y h_z$ under $H\mapsto -H$, a sharp universal asymptotic rectification ratio in $[\frac{1}{2}, 2]$ saturated on the all-rational magic ray $(\gamma_x,\gamma_y,\gamma_z)=(9,4,1), \mathbf{n}=(\frac{2}{3},\frac{3}{8},\frac{6}{5})$ (with finite-$t$ Chiral Diode Sign-Flip at $t=12$: $\kappa_{\mathrm{cb}}(+12\mathbf{n})>0>\kappa_{\mathrm{cb}}(-12\mathbf{n})$), and an exact 5-parameter rank-2 quadratic law.
3. **Exact Optimal Dephasing Window & Sharp $|h_\perp|=1$ Phase Transition on $K_2(\gamma)$ (Theorem 5.1):**
   Exact stability boundary $h_{\perp,c}^2(\gamma) = \frac{(2\gamma+1)^3}{4(\gamma-1)^2(2\gamma+3)}$ with $SU(2)$ immunity pole at $\gamma=1$, unbounded positive window for $|h_\perp|\le 1$, bounded optimal window $(\gamma_-,\gamma_+)$ for $|h_\perp|>1$, and discontinuous Zeno limit $\lim_{\gamma\to\infty}\kappa_{\mathrm{cb}} = 1 - h_\perp^2 < 1$.
4. **Universal Coherent Quantum Zeno Curvature Deficit Master Equation, Spectator-Dephasing Shielding & Three-Way Non-Edge Classification (Theorem 6.1):**
   Exact Schur-complement reduction via Sherman–Morrison inversion of $M_{\mathrm{deph}}^{(a)}$ on $\mathcal{M}=\mathcal{D}\cup\mathcal{O}_{\mathrm{slow}}^{\ker}$ (dimension $N^2+|\mathcal{O}_{\mathrm{slow}}^{\ker}|$, equaling $N^2$ for complete $R$), yielding the single-edge law $c_N = \frac{N+1}{3(N+2)}\in[\frac{1}{4},\frac{1}{3})$, Spectator-Dephasing Shielding $c_3(s)=\frac{(s+1)^2}{(2s+1)(2s+3)}$ on $K_3$, the exact all-to-all law $\kappa_{\mathrm{Zeno}}(K_N, h(J_N-I_N))=\frac{N+2}{2N}-\frac{N^3}{2(N+2)}h^2$ ($h_c=\frac{N+2}{N^2}$, certified in $\mathbb{Q}(i)$ for $N=2,\dots,6$), and an exact three-way Non-Edge Classification: zero-threshold $\kappa_{\mathrm{BE}}^{\mathrm{cb}}(\gamma)=\kappa_{\mathrm{Zeno}}=-\infty$ catastrophe for distance-$\ge 3$ non-edges ($P_4+\frac{1}{1000}H_{03}$) and for distance-$2$ non-edges admitting a distance-$\ge 3$ $\mathcal{O}_{\mathrm{slow}}^{\ker}$ witness ($P_4+\frac{1}{1000}H_{02}$), vs. a finite Hard Zeno Wall on diameter-$2$ graphs (exact $h_{\mathrm{wall}}^2 = \frac{15}{32}$ on $P_3 + h H_{02}$).
5. **48-Vertex $W(F_4)$ RG Bridge Coherent Zeno Upper Bounds & Non-Edge Catastrophe (Theorem 7.1):**
   Exact inter-shell penalty weight $\mathrm{pen}_y = \frac{463}{50} h_{\mathrm{RG}}^2$ per vertex on the global $W(F_4)$-invariant Cartan subspace $(x_L,y_L,x_S,y_S)$, exact rational necessary upper bounds for $\kappa_{\mathrm{Zeno}}\ge 0$ in both decoupled $2\times 2$ single-shell blocks (strict short-root dominance) and the full $4\times 4$ Hermitian block with exact $L$–$S$ $G_2^{\mathrm{coh,jump}}$ cross-couplings, plus zero-threshold $\kappa_{\mathrm{BE}}^{\mathrm{cb}}(\gamma)=\kappa_{\mathrm{Zeno}}=-\infty$ catastrophe across both all $336$ distance-$3$ pairs and all $144$ distance-$2$ $A_{SS90}$ pairs (via an explicit $135^\circ$ long-root $\mathcal{O}_{\mathrm{slow}}^{\ker}$ witness).

## Two-Layer Verification

- **Layer 1 — Lean 4.36.0 (`Init`-only, zero Mathlib, zero `sorry`, zero warnings, zero custom axioms):**
  ```bash
  lean -DwarningAsError=true lean/QuaternionicChiralZenoCurvature.lean
  ```
  Proves 29 extracted algebraic theorems (`thm01`–`thm29`) covering the quaternion algebra, Moore determinant cubic, chiral helicity splitting, AM–GM universal rectification bound $\le 2$, rank-2 conical cusp and internal rotation, $K_2(\gamma)$ phase transition, Sherman–Morrison Zeno inverse, single-edge law, spectator shielding, $K_N$ all-to-all Cauchy–Schwarz identity and evaluations, $W(F_4)$ $2\times 2$/$4\times 4$ rational determinant identities, and the exact $P_3+hH_{02}$ $2\times 2$ Hard Zeno Wall $h_{\mathrm{wall}}^2=\frac{15}{32}$.
- **Layer 2 — Exact $\mathbb{Q}(i)$ Zero-Float Verification Suite (`verify/verify_zero_float.py`):**
  ```bash
  python3 verify/verify_zero_float.py
  ```
  Runs 6 independent exact arithmetic suites (`fractions.Fraction` over $\mathbb{Q}(i)$ with Hermitian $LDL^*$ Bunch–Kaufman pivoting and AST-verified zero floating-point operations) and reproduces `verify/c26_exact_certificate.json` with `master_sha256 = 01a75dfaabce991e3ea63115cb259d7bc8f9791ed0bfd3174ad8763a6b5f2b84`.
