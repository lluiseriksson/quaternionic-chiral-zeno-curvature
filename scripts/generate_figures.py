#!/usr/bin/env python3
"""
Generate publication-grade vector PDF + PNG figures for ARR-2026-6CP940BKE88ET8R2 (Cycle 26):
  1) figures/fig1_pauli_chiral_diode_and_hormander_trichotomy.{pdf,png}
  2) figures/fig2_optimal_dephasing_window_and_zeno_deficit_wf4.{pdf,png}
Uses TrueType font embedding (pdf.fonttype = 42, zero Type-3 fonts) and clean mathtext.
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.2,
    "axes.labelsize": 9.5,
    "legend.fontsize": 7.9,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.linewidth": 0.8,
    "lines.linewidth": 1.6,
})

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "figures")
os.makedirs(OUT_DIR, exist_ok=True)


def pauli_kcb_min_root(gx, gy, gz, hx, hy, hz):
    """Exact minimum real root of the 3x3 quaternionic Pauli Moore cubic."""
    c3 = -(gx * gy * gz)
    c2 = gx*gx*gy*gy + gy*gy*gz*gz + gz*gz*gx*gx + 4.0*gx*gy*gz*(gx + gy + gz)
    c1 = -(2.0*gx*gx*gy*gy*(gx + gy) + 2.0*gy*gy*gz*gz*(gy + gz) + 2.0*gz*gz*gx*gx*(gz + gx)
           + 4.0*gx*gy*gz*(gx*gx + gy*gy + gz*gz)
           + 16.0*gx*gy*gz*(gx*gy + gy*gz + gz*gx)
           - gx*(gy - gz)**2 * hx*hx
           - gy*(gz - gx)**2 * hy*hy
           - gz*(gx - gy)**2 * hz*hz)
    c0 = (4.0*gx**3*gy**3 + 12.0*gx**3*gy**2*gz + 12.0*gx**3*gy*gz**2 + 4.0*gx**3*gz**3
          + 12.0*gx**2*gy**3*gz + 24.0*gx**2*gy**2*gz**2 + 12.0*gx**2*gy*gz**3
          + 12.0*gx*gy**3*gz**2 + 12.0*gx*gy**2*gz**3 + 4.0*gy**3*gz**3
          - (gy - gz)**2 * (gy*gz + gx*(gy + gz) + 2.0*gx*gx) * hx*hx
          - (gz - gx)**2 * (gz*gx + gy*(gz + gx) + 2.0*gy*gy) * hy*hy
          - (gx - gy)**2 * (gx*gy + gz*(gx + gy) + 2.0*gz*gz) * hz*hz
          - 2.0*(gx - gy)*(gy - gz)*(gz - gx) * hx*hy*hz)
    roots = np.roots([c3, c2, c1, c0])
    real_roots = np.real(roots[np.abs(np.imag(roots)) < 1e-7])
    return float(np.min(real_roots))


def make_fig1():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.45), dpi=220)
    fig.subplots_adjust(left=0.068, right=0.985, bottom=0.132, top=0.895, wspace=0.24)

    # --- Panel (a): Four-Regime Hormander Escape Trichotomy ---
    h = np.linspace(0.0, 0.85, 500)
    k_reg0 = np.full_like(h, 0.75)
    k_reg1 = 1.0 - 0.5 * np.sqrt(1.0 + (16.0 / 3.0) * h**2)
    k_reg2 = 0.5 - 2.0 * h**2 - h * np.sqrt(4.0 * h**2 + 1.0)

    ax1.axhline(0.0, color="#666666", lw=0.8, ls=":", zorder=1)
    ax1.plot(h, k_reg0, color="#1b7837", lw=2.0, label=r"Regime 0: Isotropic $(\frac{1}{4},\frac{1}{4},\frac{1}{4})$ (immune)")
    ax1.plot(h, k_reg1, color="#2166ac", lw=1.9, ls="--", label=r"Regime I: Internal rot. $(\frac{3}{4},\frac{1}{4},0;\,h\sigma_z)$ (linear)")
    ax1.plot(h, k_reg2, color="#d95f02", lw=2.0, label=r"Regime II: Hypoelliptic $(\frac{1}{4},\frac{1}{4},0;\,h\sigma_x)$ (cusp + $-4h^2$)")

    # Regime III: true value k(0) = 2, dropping instantaneously to -inf for h > 0
    ax1.plot([0.0], [2.0], marker="o", ms=5.8, color="#b2182b", mfc="white", mew=1.7, zorder=5)
    ax1.annotate("", xy=(0.014, -2.75), xytext=(0.014, 1.92),
                 arrowprops=dict(arrowstyle="-|>", color="#b2182b", lw=1.6, ls="-"))
    ax1.text(0.055, 2.08, r"Regime III: $(1,0,0;\,h\sigma_z)$" + "\n" + r"$\kappa_{\mathrm{cb}}(0)=2 \to -\infty$ for all $h\neq 0$",
             color="#b2182b", fontsize=7.8, va="top",
             bbox=dict(boxstyle="round,pad=0.28", fc="#fff5f5", ec="#b2182b", lw=0.7))

    hc = 1.0 / (2.0 * np.sqrt(3.0))
    ax1.scatter([hc], [0.0], color="#d95f02", s=30, zorder=6)
    ax1.annotate(r"$h_c = \frac{1}{2\sqrt{3}}$", xy=(hc, 0.0), xytext=(0.45, -0.05),
                 fontsize=8.3, color="#a63603",
                 arrowprops=dict(arrowstyle="->", color="#a63603", lw=0.9))
    ax1.annotate(r"Conical $-|h|$ cusp", xy=(0.045, 0.45), xytext=(0.12, -0.92),
                 fontsize=7.9, color="#a63603",
                 arrowprops=dict(arrowstyle="->", color="#a63603", lw=0.9))

    ax1.set_xlim(-0.03, 0.85)
    ax1.set_ylim(-2.95, 2.35)
    ax1.set_xlabel(r"Coherent drive amplitude $|h|$")
    ax1.set_ylabel(r"Complete Bakry-Emery curvature $\kappa_{\mathrm{cb}}$")
    ax1.set_title("(a) Four-Regime Hörmander Escape Trichotomy")
    ax1.legend(loc="lower left", frameon=True, framealpha=0.94, edgecolor="#cccccc")
    ax1.grid(True, alpha=0.22, lw=0.6)

    # --- Panel (b): Chiral Curvature Rectification Diode on Magic Ray ---
    gx, gy, gz = 9.0, 4.0, 1.0
    nx, ny, nz = 2.0 / 3.0, 3.0 / 8.0, 6.0 / 5.0
    t_vals = np.linspace(0.0, 32.0, 320)
    kp = np.array([pauli_kcb_min_root(gx, gy, gz, t*nx, t*ny, t*nz) for t in t_vals])
    km = np.array([pauli_kcb_min_root(gx, gy, gz, -t*nx, -t*ny, -t*nz) for t in t_vals])

    mask_diode = (kp > 0.0) & (km < 0.0)
    ax2.fill_between(t_vals, km, kp, where=mask_diode, color="#fee090", alpha=0.50,
                     label=r"Chiral diode window ($\kappa_+ > 0 > \kappa_-$)")
    ax2.axhline(0.0, color="#666666", lw=0.8, ls=":", zorder=1)
    ax2.plot(t_vals, kp, color="#2166ac", lw=2.0, label=r"Forward drive $+t\mathbf{n}$")
    ax2.plot(t_vals, km, color="#b2182b", lw=2.0, ls="--", label=r"Reversed drive $-t\mathbf{n}$")

    kp12 = pauli_kcb_min_root(gx, gy, gz, 12*nx, 12*ny, 12*nz)
    km12 = pauli_kcb_min_root(gx, gy, gz, -12*nx, -12*ny, -12*nz)
    ax2.scatter([12.0, 12.0], [kp12, km12], color=["#2166ac", "#b2182b"], s=36, zorder=6)
    ax2.vlines(12.0, km12, kp12, color="#444444", lw=1.0, ls=":")
    ax2.annotate(r"$t=12:\;+1.857$", xy=(12.0, kp12), xytext=(6.2, 8.8),
                 fontsize=7.9, color="#2166ac",
                 arrowprops=dict(arrowstyle="->", color="#2166ac", lw=0.9))
    ax2.annotate(r"$t=12:\;-2.082$", xy=(12.0, km12), xytext=(2.8, -14.0),
                 fontsize=7.9, color="#b2182b",
                 arrowprops=dict(arrowstyle="->", color="#b2182b", lw=0.9))

    ax2.set_xlim(0.0, 32.0)
    ax2.set_ylim(-48.0, 14.5)
    ax2.set_xlabel(r"Drive scale $t$ along magic ray $\mathbf{n}=(\frac{2}{3},\frac{3}{8},\frac{6}{5})$")
    ax2.set_ylabel(r"Complete Bakry-Emery curvature $\kappa_{\mathrm{cb}}(\pm t\mathbf{n})$")
    ax2.set_title(r"(b) Chiral Curvature Rectification Diode ($\vec{\gamma}=(9,4,1)$)")
    ax2.legend(loc="lower left", frameon=True, framealpha=0.94, edgecolor="#cccccc")
    ax2.grid(True, alpha=0.22, lw=0.6)

    # Clean inset positioned in upper right empty region with opaque white backdrop
    ax_in = ax2.inset_axes([0.57, 0.61, 0.40, 0.32])
    ax_in.set_facecolor("white")
    t_log = np.geomspace(50.0, 2000.0, 120)
    rat = np.array([abs(pauli_kcb_min_root(gx, gy, gz, -t*nx, -t*ny, -t*nz))
                    / abs(pauli_kcb_min_root(gx, gy, gz, t*nx, t*ny, t*nz))
                    for t in t_log])
    ax_in.semilogx(t_log, rat, color="#762a83", lw=1.6)
    ax_in.axhline(2.0, color="#333333", lw=0.9, ls="--")
    r1000 = abs(pauli_kcb_min_root(gx, gy, gz, -1000*nx, -1000*ny, -1000*nz)) / abs(pauli_kcb_min_root(gx, gy, gz, 1000*nx, 1000*ny, 1000*nz))
    ax_in.scatter([1000.0], [r1000], color="#762a83", s=18, zorder=5)
    ax_in.text(140.0, 2.08, r"AM-GM ceiling $=2$", fontsize=7.0, color="#333333")
    ax_in.set_xlim(50.0, 2000.0)
    ax_in.set_ylim(1.94, 2.24)
    ax_in.set_title(r"Rectification ratio", fontsize=7.5, pad=2.5)
    ax_in.set_xlabel(r"$t$", fontsize=7.2, labelpad=1, bbox=dict(fc="white", ec="none", pad=0.5))
    ax_in.set_ylabel(r"$|\kappa_-|/|\kappa_+|$", fontsize=7.2, labelpad=1, bbox=dict(fc="white", ec="none", pad=0.5))
    ax_in.tick_params(labelsize=6.8)
    ax_in.grid(True, alpha=0.22, lw=0.5)

    for ext in ("pdf", "png"):
        out = os.path.join(OUT_DIR, f"fig1_pauli_chiral_diode_and_hormander_trichotomy.{ext}")
        fig.savefig(out, dpi=220)
    plt.close(fig)
    print("WROTE fig1")


def make_fig2():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.45), dpi=220)
    fig.subplots_adjust(left=0.068, right=0.985, bottom=0.132, top=0.895, wspace=0.24)

    # --- Panel (a): Optimal Dephasing Window & |h_perp| = 1 Phase Transition ---
    g_lo = np.linspace(0.001, 0.96, 400)
    g_hi = np.linspace(1.04, 6.0, 500)
    hc_lo = ((2.0 * g_lo + 1.0)**1.5) / (2.0 * np.abs(g_lo - 1.0) * np.sqrt(2.0 * g_lo + 3.0))
    hc_hi = ((2.0 * g_hi + 1.0)**1.5) / (2.0 * np.abs(g_hi - 1.0) * np.sqrt(2.0 * g_hi + 3.0))

    ymax = 3.25
    ax1.fill_between(g_lo, 0.0, np.minimum(hc_lo, ymax), color="#c7eae5", alpha=0.72)
    ax1.fill_between(g_hi, 0.0, np.minimum(hc_hi, ymax), color="#c7eae5", alpha=0.72,
                     label=r"Positive curvature ($\kappa_{\mathrm{cb}} > 0$)")
    ax1.fill_between([0.96, 1.04], 0.0, ymax, color="#c7eae5", alpha=0.72)
    ax1.fill_between(g_lo, np.minimum(hc_lo, ymax), ymax, color="#fddbc7", alpha=0.65)
    ax1.fill_between(g_hi, np.minimum(hc_hi, ymax), ymax, color="#fddbc7", alpha=0.65,
                     label=r"Negative curvature ($\kappa_{\mathrm{cb}} < 0$)")

    ax1.plot(g_lo, hc_lo, color="#01665e", lw=2.0, label=r"$h_{\perp,c}(\gamma)$ boundary")
    ax1.plot(g_hi, hc_hi, color="#01665e", lw=2.0)
    ax1.axvline(1.0, color="#1b7837", lw=1.2, ls=":")
    ax1.axhline(1.0, color="#b2182b", lw=1.35, ls="--", label=r"Phase transition $|h_\perp|=1$")

    ax1.axhline(1.5, color="#542788", lw=1.0, ls="-.")
    ax1.scatter([0.25, 1.0, 4.0], [1.5, 1.5, 1.5], color=["#b2182b", "#1b7837", "#b2182b"],
                s=36, zorder=6, edgecolors="black", linewidths=0.55)
    ax1.text(3.38, 1.60, r"$|h_\perp|=\frac{3}{2}$: bounded $(\gamma_-,\gamma_+)$",
             fontsize=7.6, color="#542788")
    ax1.axhline(0.75, color="#2166ac", lw=0.95, ls="-.")
    ax1.text(2.30, 0.50, r"$|h_\perp|=\frac{3}{4}$: unbounded $(\gamma_-,\infty)$, $\kappa_{\mathrm{Zeno}}=\frac{7}{16}$",
             fontsize=7.5, color="#2166ac")
    ax1.annotate(r"$SU(2)$ immunity" + "\n" + r"pole $\gamma=1$", xy=(1.0, 2.72), xytext=(1.75, 2.68),
                 fontsize=7.6, color="#1b7837",
                 bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#1b7837", lw=0.5, alpha=0.88),
                 arrowprops=dict(arrowstyle="->", color="#1b7837", lw=0.9))

    ax1.set_xlim(0.0, 6.0)
    ax1.set_ylim(0.0, ymax)
    ax1.set_xlabel(r"Dephasing strength $\gamma$ in $K_2(\gamma) + i[h_\perp\sigma_x,\cdot]$")
    ax1.set_ylabel(r"Transverse drive amplitude $|h_\perp|$")
    ax1.set_title("(a) Optimal Dephasing Window & $|h_\\perp|=1$ Phase Transition")
    ax1.legend(loc="upper right", frameon=True, framealpha=0.94, edgecolor="#cccccc", fontsize=7.5)
    ax1.grid(True, alpha=0.22, lw=0.6)

    # --- Panel (b): Universal Coherent Zeno Deficit on K_N + Spectator Shielding Inset ---
    h_grid = np.linspace(0.0, 1.05, 300)
    colors = ["#1b7837", "#2166ac", "#762a83", "#d95f02", "#b2182b"]
    hc_labels = {2: "1", 3: "5/9", 4: "3/8", 5: "7/25", 6: "2/9"}
    ax2.axhline(0.0, color="#666666", lw=0.8, ls=":", zorder=1)
    for idx, N in enumerate([2, 3, 4, 5, 6]):
        kap = (N + 2.0) / (2.0 * N) - (N**3 / (2.0 * (N + 2.0))) * h_grid**2
        ax2.plot(h_grid, kap, color=colors[idx], lw=1.8,
                 label=rf"$K_{N}$: $h_c = {hc_labels[N]}$")
        hc_n = (N + 2.0) / (N * N)
        ax2.scatter([hc_n], [0.0], color=colors[idx], s=24, zorder=5)
        for h_pt in (0.5, 1.0):
            k_pt = (N + 2.0) / (2.0 * N) - (N**3 / (2.0 * (N + 2.0))) * h_pt**2
            if k_pt >= -6.2:
                ax2.scatter([h_pt], [k_pt], color=colors[idx], marker="s", s=22, zorder=6)

    ax2.set_xlim(0.0, 1.05)
    ax2.set_ylim(-6.2, 1.50)
    ax2.set_xlabel(r"All-to-all coherent drive $h$ in $H = h(J_N - I_N)$")
    ax2.set_ylabel(r"Zeno curvature $\kappa_{\mathrm{Zeno}}(K_N, h(J_N-I_N))$")
    ax2.set_title(r"(b) Coherent Zeno Curvature Deficit Law on $K_N$")
    ax2.legend(loc="lower left", frameon=True, framealpha=0.94, edgecolor="#cccccc", fontsize=7.6)
    ax2.grid(True, alpha=0.22, lw=0.6)

    ax_in = ax2.inset_axes([0.58, 0.61, 0.39, 0.31])
    ax_in.set_facecolor("white")
    ax_in.patch.set_alpha(0.98)
    s_grid = np.linspace(0.5, 12.0, 200)
    c3_s = (s_grid + 1.0)**2 / ((2.0 * s_grid + 1.0) * (2.0 * s_grid + 3.0))
    ax_in.plot(s_grid, c3_s, color="#01665e", lw=1.6)
    ax_in.axhline(0.25, color="#555555", lw=0.8, ls="--")
    ax_in.scatter([1.0, 10.0], [4.0 / 15.0, 121.0 / 483.0], color="#b2182b", s=18, zorder=5)
    ax_in.text(1.5, 0.268, r"$s=1:\,\frac{4}{15}$", fontsize=6.9, color="#b2182b")
    ax_in.text(5.1, 0.256, r"$s\to\infty:\,\frac{1}{4}$", fontsize=6.9, color="#333333")
    ax_in.set_xlim(0.5, 12.0)
    ax_in.set_ylim(0.246, 0.285)
    ax_in.set_title(r"$K_3$ Spectator Shielding", fontsize=7.5, pad=2.5)
    ax_in.set_xlabel(r"Spectator weight $s=c_2$", fontsize=6.9, labelpad=1, bbox=dict(fc="white", ec="none", pad=0.5))
    ax_in.set_ylabel(r"$c_3(s)$", fontsize=6.9, labelpad=1, bbox=dict(fc="white", ec="none", pad=0.5))
    ax_in.tick_params(labelsize=6.5)
    ax_in.grid(True, alpha=0.22, lw=0.5)

    for ext in ("pdf", "png"):
        out = os.path.join(OUT_DIR, f"fig2_optimal_dephasing_window_and_zeno_deficit_wf4.{ext}")
        fig.savefig(out, dpi=220)
    plt.close(fig)
    print("WROTE fig2")


if __name__ == "__main__":
    make_fig1()
    make_fig2()
