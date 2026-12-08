"""
verify_zero_float.py — Exact Zero-Float Rational Q(i) Verification Suite for
ARR-2026-6CP940BKE88ET8R2 (Cycle 26):
  "Quaternionic Reduction, Chiral Curvature Rectification, the Hormander Escape
   Trichotomy, and the Coherent Quantum Zeno Curvature Deficit for Driven
   Lindblad Semigroups"

STRICT ZERO-FLOAT POLICY:
  No floats, no complex(), no math/numpy/scipy anywhere in this file.
  All arithmetic uses exact Python `fractions.Fraction` and Gaussian rationals Q(i).

Suites:
  Suite 1: Exact 6x6 Q(i) Pauli Choi vs 3x3 Quaternionic Moore Cubic across all 4 Hormander regimes
           (Immunity, Internal Rotation, Hypoelliptic Rank-2 Cusp, Rank-1 Catastrophic -inf)
  Suite 2: Exact Chiral Curvature Rectification Diode on all-rational magic ray (9,4,1), (2/3,3/8,6/5)
           (6x6 Q(i) LDL* sign-flip at t=12 & asymptotic ratio -> 2 bracketing at t=1000)
  Suite 3: Exact K_2(gamma) + h*sigma_x Optimal Dephasing Window [gamma_-(h), gamma_+(h)] &
           |h|=1 finite-vs-infinite window phase transition via exact 6x6 Q(i) LDL* inertia
  Suite 4: Exact Universal Coherent Quantum Zeno Master Equation in Q(i): K_N all-to-all exact law
           (N=2,3,4,5,6), K_3 single-edge + spectator-dephasing shielding, P_3 complex-Peierls with
           O_slow^ker vs full 27x27 Q(i) Choi, P_3 + h*H_02 exact Hard Zeno Wall h_wall^2 = 15/32,
           and zero-threshold finite-gamma + Zeno catastrophes on P_4 + (1/1000)*H_03 and P_4 + (1/1000)*H_02
  Suite 5: Exact 48-vertex W(F_4) RG Bridge Coherent Zeno certification (corrected -1/2 2-hop Schur S_cl,
           2x2 single-shell & 4x4 W(F_4)-invariant Hermitian thresholds with G2_coh_jump, plus
           336 distance-3 pairs & explicit 4-root A_SS90 O_slow^ker zero-threshold catastrophe witness)
  Suite 6: Strict AST zero-float self-audit (ZERO_FLOAT_AST_CLEAN) + canonical master_sha256
"""

import ast
import hashlib
import json
from fractions import Fraction
from pathlib import Path

ZERO = Fraction(0)
ONE = Fraction(1)
TWO = Fraction(2)
HALF = Fraction(1, 2)
QUARTER = Fraction(1, 4)


class QI:
    """Exact Gaussian rational a + b*i over Q."""
    __slots__ = ("re", "im")

    def __init__(self, re, im=ZERO):
        self.re = re if isinstance(re, Fraction) else Fraction(re)
        self.im = im if isinstance(im, Fraction) else Fraction(im)

    def __add__(self, o):
        if not isinstance(o, QI):
            o = QI(o)
        return QI(self.re + o.re, self.im + o.im)

    def __sub__(self, o):
        if not isinstance(o, QI):
            o = QI(o)
        return QI(self.re - o.re, self.im - o.im)

    def __neg__(self):
        return QI(-self.re, -self.im)

    def __mul__(self, o):
        if not isinstance(o, QI):
            o = QI(o)
        return QI(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def __truediv__(self, o):
        if not isinstance(o, QI):
            o = QI(o)
        d = o.re * o.re + o.im * o.im
        if d == ZERO:
            raise ZeroDivisionError("Division by zero in QI")
        return QI((self.re * o.re + self.im * o.im) / d,
                  (self.im * o.re - self.re * o.im) / d)

    def conj(self):
        return QI(self.re, -self.im)

    def norm2(self):
        return self.re * self.re + self.im * self.im

    def is_zero(self):
        return self.re == ZERO and self.im == ZERO

    def __eq__(self, o):
        if not isinstance(o, QI):
            o = QI(o)
        return self.re == o.re and self.im == o.im

    def __repr__(self):
        return f"QI({self.re},{self.im})"


Q0 = QI(ZERO)
Q1 = QI(ONE)
QI_UNIT = QI(ZERO, ONE)


def mat_zeros(n, m=None):
    if m is None:
        m = n
    return [[Q0 for _ in range(m)] for _ in range(n)]


def mat_mul(A, B):
    n = len(A)
    k = len(B)
    m = len(B[0])
    C = [[Q0 for _ in range(m)] for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        Ci = C[i]
        for t in range(k):
            a = Ai[t]
            if a.is_zero():
                continue
            Bt = B[t]
            for j in range(m):
                b = Bt[j]
                if not b.is_zero():
                    Ci[j] = Ci[j] + a * b
    return C


def mat_adj(A):
    n = len(A)
    m = len(A[0])
    return [[A[i][j].conj() for i in range(n)] for j in range(m)]


def mat_add(A, B, scale_b=Q1):
    n = len(A)
    m = len(A[0])
    return [[A[i][j] + scale_b * B[i][j] for j in range(m)] for i in range(n)]


def mat_sub(A, B):
    return mat_add(A, B, -Q1)


def mat_smul(s, A):
    if not isinstance(s, QI):
        s = QI(s)
    return [[s * x for x in row] for row in A]


def mat_det_qi(M):
    """Exact Gaussian elimination determinant over Q(i)."""
    n = len(M)
    A = [[M[i][j] for j in range(n)] for i in range(n)]
    det = Q1
    for i in range(n):
        piv = -1
        for r in range(i, n):
            if not A[r][i].is_zero():
                piv = r
                break
        if piv == -1:
            return Q0
        if piv != i:
            A[i], A[piv] = A[piv], A[i]
            det = -det
        pv = A[i][i]
        det = det * pv
        for r in range(i + 1, n):
            if A[r][i].is_zero():
                continue
            fac = A[r][i] / pv
            for c in range(i + 1, n):
                A[r][c] = A[r][c] - fac * A[i][c]
    return det


def hermitian_ldlt_inertia(M):
    """Exact Sylvester inertia (n_pos, n_zero, n_neg) of Hermitian matrix M over Q(i)
    using exact 1x1 / 2x2 Hermitian pivoting (zero floats)."""
    n = len(M)
    A = [[M[i][j] for j in range(n)] for i in range(n)]
    for i in range(n):
        assert A[i][i].im == ZERO, f"Non-real diagonal at {i}: {A[i][i]}"
        for j in range(i + 1, n):
            assert A[i][j] == A[j][i].conj(), f"Non-Hermitian at ({i},{j})"

    n_pos = 0
    n_zero = 0
    n_neg = 0
    k = 0
    while k < n:
        piv = -1
        for i in range(k, n):
            if A[i][i].re != ZERO:
                piv = i
                break
        if piv != -1:
            if piv != k:
                A[k], A[piv] = A[piv], A[k]
                for r in range(n):
                    A[r][k], A[r][piv] = A[r][piv], A[r][k]
            d = A[k][k].re
            if d > ZERO:
                n_pos += 1
            else:
                n_neg += 1
            inv_d = QI(ONE / d)
            for i in range(k + 1, n):
                lik = A[i][k]
                if lik.is_zero():
                    continue
                fac = lik * inv_d
                for j in range(i, n):
                    ljk = A[j][k]
                    if not ljk.is_zero():
                        val = A[i][j] - fac * ljk.conj()
                        A[i][j] = val
                        if i != j:
                            A[j][i] = val.conj()
            k += 1
        else:
            found = None
            for i in range(k, n):
                for j in range(i + 1, n):
                    if not A[i][j].is_zero():
                        found = (i, j)
                        break
                if found is not None:
                    break
            if found is None:
                n_zero += n - k
                break
            p, q = found
            if p != k:
                A[k], A[p] = A[p], A[k]
                for r in range(n):
                    A[r][k], A[r][p] = A[r][p], A[r][k]
                if q == k:
                    q = p
            if q != k + 1:
                A[k + 1], A[q] = A[q], A[k + 1]
                for r in range(n):
                    A[r][k + 1], A[r][q] = A[r][q], A[r][k + 1]
            b = A[k][k + 1]
            assert not b.is_zero()
            n_pos += 1
            n_neg += 1
            inv_b = Q1 / b
            inv_bc = Q1 / b.conj()
            for i in range(k + 2, n):
                ui0 = A[i][k]
                ui1 = A[i][k + 1]
                if ui0.is_zero() and ui1.is_zero():
                    continue
                c0 = ui1 * inv_b
                c1 = ui0 * inv_bc
                for j in range(i, n):
                    uj0 = A[j][k].conj()
                    uj1 = A[j][k + 1].conj()
                    val = A[i][j] - (c0 * uj0 + c1 * uj1)
                    A[i][j] = val
                    if i != j:
                        A[j][i] = val.conj()
            k += 2
    return (n_pos, n_zero, n_neg)


def solve_linear_real(M, B):
    """Exact rational solve M * X = B where M is m x m real Fraction SPD and B is m x p QI."""
    m = len(M)
    p = len(B[0])
    A = [[M[i][j] for j in range(m)] for i in range(m)]
    X = [[B[i][j] for j in range(p)] for i in range(m)]
    for i in range(m):
        piv = i
        while piv < m and A[piv][i] == ZERO:
            piv += 1
        assert piv < m, "Singular matrix in solve_linear_real"
        if piv != i:
            A[i], A[piv] = A[piv], A[i]
            X[i], X[piv] = X[piv], X[i]
        pv = A[i][i]
        for c in range(i, m):
            A[i][c] = A[i][c] / pv
        inv_pv = QI(ONE / pv)
        for c in range(p):
            X[i][c] = X[i][c] * inv_pv
        for r in range(m):
            if r == i or A[r][i] == ZERO:
                continue
            fac = A[r][i]
            for c in range(i, m):
                A[r][c] = A[r][c] - fac * A[i][c]
            qfac = QI(fac)
            for c in range(p):
                X[r][c] = X[r][c] - qfac * X[i][c]
    return X


def pauli_moore_det(gx, gy, gz, hx, hy, hz, k):
    """Exact Moore determinant of the 3x3 quaternionic Pauli pencil G2 - k*G1."""
    c3 = -(gx * gy * gz)
    c2 = gx*gx*gy*gy + gy*gy*gz*gz + gz*gz*gx*gx + Fraction(4)*gx*gy*gz*(gx + gy + gz)
    c1 = -(TWO*gx*gx*gy*gy*(gx + gy) + TWO*gy*gy*gz*gz*(gy + gz) + TWO*gz*gz*gx*gx*(gz + gx)
           + Fraction(4)*gx*gy*gz*(gx*gx + gy*gy + gz*gz)
           + Fraction(16)*gx*gy*gz*(gx*gy + gy*gz + gz*gx)
           - gx*(gy - gz)*(gy - gz)*hx*hx
           - gy*(gz - gx)*(gz - gx)*hy*hy
           - gz*(gx - gy)*(gx - gy)*hz*hz)
    c0 = (Fraction(4)*gx*gx*gx*gy*gy*gy + Fraction(12)*gx*gx*gx*gy*gy*gz
          + Fraction(12)*gx*gx*gx*gy*gz*gz + Fraction(4)*gx*gx*gx*gz*gz*gz
          + Fraction(12)*gx*gx*gy*gy*gy*gz + Fraction(24)*gx*gx*gy*gy*gz*gz
          + Fraction(12)*gx*gx*gy*gz*gz*gz + Fraction(12)*gx*gy*gy*gy*gz*gz
          + Fraction(12)*gx*gy*gy*gz*gz*gz + Fraction(4)*gy*gy*gy*gz*gz*gz
          - (gy - gz)*(gy - gz)*(gy*gz + gx*(gy + gz) + TWO*gx*gx)*hx*hx
          - (gz - gx)*(gz - gx)*(gz*gx + gy*(gz + gx) + TWO*gy*gy)*hy*hy
          - (gx - gy)*(gx - gy)*(gx*gy + gz*(gx + gy) + TWO*gz*gz)*hz*hz
          - TWO*(gx - gy)*(gy - gz)*(gz - gx)*hx*hy*hz)
    return Fraction(32) * (c3*k*k*k + c2*k*k + c1*k + c0)


def build_pauli_choi_6x6(gx, gy, gz, hx, hy, hz):
    """Exact 6x6 Q(i) Choi matrices G1, G2 on traceless Pauli basis {sx, sy, sz}."""
    sx = [[Q0, Q1], [Q1, Q0]]
    sy = [[Q0, -QI_UNIT], [QI_UNIT, Q0]]
    sz = [[Q1, Q0], [Q0, -Q1]]
    paulis = [sx, sy, sz]
    gams = [gx, gy, gz]
    H = mat_add(mat_add(mat_smul(hx, sx), mat_smul(hy, sy)), mat_smul(hz, sz))

    def L_op(X):
        res = mat_smul(QI_UNIT, mat_sub(mat_mul(H, X), mat_mul(X, H)))
        for P, g in zip(paulis, gams):
            if g != ZERO:
                res = mat_add(res, mat_smul(g, mat_sub(mat_mul(mat_mul(P, X), P), X)))
        return res

    def Gam(X, Y):
        Xh = mat_adj(X)
        return mat_smul(HALF, mat_sub(mat_sub(L_op(mat_mul(Xh, Y)), mat_mul(L_op(Xh), Y)),
                                      mat_mul(Xh, L_op(Y))))

    LE = [L_op(P) for P in paulis]
    G1 = mat_zeros(6)
    G2 = mat_zeros(6)
    for p in range(3):
        for q in range(3):
            g1 = Gam(paulis[p], paulis[q])
            g2 = mat_smul(HALF, mat_sub(mat_sub(L_op(g1), Gam(LE[p], paulis[q])),
                                        Gam(paulis[p], LE[q])))
            for i in range(2):
                for j in range(2):
                    G1[2*p + i][2*q + j] = g1[i][j]
                    G2[2*p + i][2*q + j] = g2[i][j]
    return G1, G2


def run_suite_1():
    """Suite 1: Exact 6x6 Q(i) Pauli Choi vs 3x3 Quaternionic Moore Cubic across all 4 Hormander regimes."""
    G1, G2 = build_pauli_choi_6x6(Fraction(2), Fraction(3), Fraction(5),
                                  Fraction(7), Fraction(11), Fraction(13))
    for k_val in [Fraction(0), Fraction(1), Fraction(-3), Fraction(5, 2)]:
        M = mat_sub(G2, mat_smul(k_val, G1))
        d6 = mat_det_qi(M)
        dm = pauli_moore_det(Fraction(2), Fraction(3), Fraction(5),
                             Fraction(7), Fraction(11), Fraction(13), k_val)
        assert d6.im == ZERO and d6.re == dm * dm, f"Moore det mismatch at k={k_val}"

    # Regime 0: Isotropic immunity (1/4, 1/4, 1/4) under huge drive (7, -5, 11) -> exact k_cb = 3/4
    G1_iso, G2_iso = build_pauli_choi_6x6(QUARTER, QUARTER, QUARTER,
                                          Fraction(7), Fraction(-5), Fraction(11))
    in_eq = hermitian_ldlt_inertia(mat_sub(G2_iso, mat_smul(Fraction(3, 4), G1_iso)))
    in_hi = hermitian_ldlt_inertia(mat_sub(G2_iso, mat_smul(Fraction(3, 4) + Fraction(1, 1000), G1_iso)))
    assert in_eq == (4, 2, 0) and in_hi == (4, 0, 2)

    # Regime I: Internal rotation (3, 1, 0; 0, 0, 4) -> 4 - 2*sqrt(19/3) in (-1034/1000, -1033/1000)
    G1_r1, G2_r1 = build_pauli_choi_6x6(Fraction(3), Fraction(1), ZERO, ZERO, ZERO, Fraction(4))
    assert hermitian_ldlt_inertia(mat_sub(G2_r1, mat_smul(Fraction(-1034, 1000), G1_r1)))[2] == 0
    assert hermitian_ldlt_inertia(mat_sub(G2_r1, mat_smul(Fraction(-1033, 1000), G1_r1)))[2] == 2

    # Regime II: Hypoelliptic rank-2 (1/4, 1/4, 0; h, 0, 0) conical cusp & h_c = 1/(2*sqrt(3))
    G1_a, G2_a = build_pauli_choi_6x6(QUARTER, QUARTER, ZERO, QUARTER, ZERO, ZERO)
    G1_b, G2_b = build_pauli_choi_6x6(QUARTER, QUARTER, ZERO, Fraction(1, 3), ZERO, ZERO)
    G1_c, G2_c = build_pauli_choi_6x6(QUARTER, QUARTER, ZERO, HALF, ZERO, ZERO)
    assert hermitian_ldlt_inertia(G2_a)[2] == 0
    assert hermitian_ldlt_inertia(G2_b)[2] == 2
    assert hermitian_ldlt_inertia(mat_sub(G2_c, mat_smul(Fraction(-708, 1000), G1_c)))[2] == 0
    assert hermitian_ldlt_inertia(mat_sub(G2_c, mat_smul(Fraction(-707, 1000), G1_c)))[2] == 2

    # Regime III: Rank-1 pure dephasing (1, 0, 0; 0, 0, 1/10) -> catastrophic -inf collapse!
    G1_p0, G2_p0 = build_pauli_choi_6x6(ONE, ZERO, ZERO, ZERO, ZERO, ZERO)
    assert hermitian_ldlt_inertia(mat_sub(G2_p0, mat_smul(TWO, G1_p0)))[2] == 0
    G1_p1, G2_p1 = build_pauli_choi_6x6(ONE, ZERO, ZERO, ZERO, ZERO, Fraction(1, 10))
    in_p1 = hermitian_ldlt_inertia(mat_sub(G2_p1, mat_smul(Fraction(-1000000), G1_p1)))
    assert in_p1[2] == 2

    return {
        "suite1_status": "PASS",
        "moore_det_6x6_exact_checks": 4,
        "isotropic_kcb": "3/4",
        "rank2_h_half_bracket": "(-708/1000, -707/1000)",
        "rank1_dephasing_h0_kcb": "2",
        "rank1_dephasing_h0p1_neg_inertia_at_minus_1e6": in_p1[2],
    }


def run_suite_2():
    """Suite 2: Exact Chiral Curvature Rectification Diode on all-rational magic ray (9,4,1), n=(2/3,3/8,6/5)."""
    gx, gy, gz = Fraction(9), Fraction(4), Fraction(1)
    nx, ny, nz = Fraction(2, 3), Fraction(3, 8), Fraction(6, 5)

    t12 = Fraction(12)
    G1_p, G2_p = build_pauli_choi_6x6(gx, gy, gz, t12*nx, t12*ny, t12*nz)
    G1_m, G2_m = build_pauli_choi_6x6(gx, gy, gz, -t12*nx, -t12*ny, -t12*nz)
    in_p0 = hermitian_ldlt_inertia(G2_p)
    in_m0 = hermitian_ldlt_inertia(G2_m)
    assert in_p0 == (6, 0, 0), f"Expected strictly positive at +12*n, got {in_p0}"
    assert in_m0 == (4, 0, 2), f"Expected strictly negative Kramers doublet at -12*n, got {in_m0}"

    # Tight rational brackets at t = 12 via exact bisection using pauli_moore_det:
    def bracket_min_root(hx, hy, hz, lo, hi):
        # Leading coeff < 0 -> det(k) > 0 for k < r1, det(k) < 0 just above r1
        assert pauli_moore_det(gx, gy, gz, hx, hy, hz, lo) > ZERO
        assert pauli_moore_det(gx, gy, gz, hx, hy, hz, hi) < ZERO
        for _ in range(12):
            mid = (lo + hi) * HALF
            if pauli_moore_det(gx, gy, gz, hx, hy, hz, mid) > ZERO:
                lo = mid
            else:
                hi = mid
        return lo, hi

    p_lo, p_hi = bracket_min_root(t12*nx, t12*ny, t12*nz, ZERO, Fraction(5))
    m_lo, m_hi = bracket_min_root(-t12*nx, -t12*ny, -t12*nz, Fraction(-5), ZERO)
    assert hermitian_ldlt_inertia(mat_sub(G2_p, mat_smul(p_lo, G1_p))) == (6, 0, 0)
    assert hermitian_ldlt_inertia(mat_sub(G2_p, mat_smul(p_hi, G1_p))) == (4, 0, 2)
    assert hermitian_ldlt_inertia(mat_sub(G2_m, mat_smul(m_lo, G1_m))) == (6, 0, 0)
    assert hermitian_ldlt_inertia(mat_sub(G2_m, mat_smul(m_hi, G1_m))) == (4, 0, 2)

    t1000 = Fraction(1000)
    kp_lo, kp_hi = Fraction(-986), Fraction(-985)
    km_lo, km_hi = Fraction(-1969), Fraction(-1968)
    assert pauli_moore_det(gx, gy, gz, t1000*nx, t1000*ny, t1000*nz, kp_lo) > ZERO
    assert pauli_moore_det(gx, gy, gz, t1000*nx, t1000*ny, t1000*nz, kp_hi) < ZERO
    assert pauli_moore_det(gx, gy, gz, -t1000*nx, -t1000*ny, -t1000*nz, km_lo) > ZERO
    assert pauli_moore_det(gx, gy, gz, -t1000*nx, -t1000*ny, -t1000*nz, km_hi) < ZERO
    ratio_lo = (-km_hi) / (-kp_lo)
    ratio_hi = (-km_lo) / (-kp_hi)
    assert ratio_lo > Fraction(1995, 1000) and ratio_hi < Fraction(2)

    return {
        "suite2_status": "PASS",
        "diode_t12_plus_inertia_at_0": list(in_p0),
        "diode_t12_minus_inertia_at_0": list(in_m0),
        "diode_t12_plus_bracket": f"({p_lo}, {p_hi})",
        "diode_t12_minus_bracket": f"({m_lo}, {m_hi})",
        "t1000_ratio_bracket": f"({ratio_lo}, {ratio_hi})",
    }


def run_suite_3():
    """Suite 3: Exact K_2(gamma) + h*sigma_x Optimal Dephasing Window & |h|=1 phase transition."""
    for h_val in [ZERO, ONE, Fraction(5), Fraction(50)]:
        G1, G2 = build_pauli_choi_6x6(QUARTER, QUARTER, QUARTER, h_val, ZERO, ZERO)
        assert hermitian_ldlt_inertia(mat_sub(G2, mat_smul(Fraction(3, 4), G1))) == (4, 2, 0)

    for g_val in [ONE, Fraction(10), Fraction(1000)]:
        G1, G2 = build_pauli_choi_6x6(QUARTER, QUARTER, g_val * QUARTER, Fraction(3, 4), ZERO, ZERO)
        assert hermitian_ldlt_inertia(G2) == (6, 0, 0)
    G1_z, G2_z = build_pauli_choi_6x6(QUARTER, QUARTER, Fraction(10000) * QUARTER, Fraction(3, 4), ZERO, ZERO)
    assert hermitian_ldlt_inertia(mat_sub(G2_z, mat_smul(Fraction(7, 16), G1_z))) == (6, 0, 0)
    assert hermitian_ldlt_inertia(mat_sub(G2_z, mat_smul(Fraction(7, 16) + Fraction(1, 1000), G1_z))) == (4, 0, 2)

    h_sup = Fraction(3, 2)
    in_lo = hermitian_ldlt_inertia(build_pauli_choi_6x6(QUARTER, QUARTER, QUARTER * QUARTER, h_sup, ZERO, ZERO)[1])
    in_mid = hermitian_ldlt_inertia(build_pauli_choi_6x6(QUARTER, QUARTER, QUARTER, h_sup, ZERO, ZERO)[1])
    in_hi = hermitian_ldlt_inertia(build_pauli_choi_6x6(QUARTER, QUARTER, ONE, h_sup, ZERO, ZERO)[1])
    assert in_lo == (4, 0, 2) and in_mid == (6, 0, 0) and in_hi == (4, 0, 2)
    G1_s, G2_s = build_pauli_choi_6x6(QUARTER, QUARTER, Fraction(10000) * QUARTER, h_sup, ZERO, ZERO)
    assert hermitian_ldlt_inertia(mat_sub(G2_s, mat_smul(Fraction(-5, 4), G1_s))) == (6, 0, 0)
    assert hermitian_ldlt_inertia(mat_sub(G2_s, mat_smul(Fraction(-5, 4) + Fraction(1, 100), G1_s))) == (4, 0, 2)

    return {
        "suite3_status": "PASS",
        "h_three_quarters_zeno_limit": "7/16",
        "h_three_halves_inertias_g_0p25_1_4": [list(in_lo), list(in_mid), list(in_hi)],
        "h_three_halves_zeno_limit": "-5/4",
    }


def build_full_choi_qi(R, H, gam_vec):
    """Exact N^3 x N^3 Q(i) Choi matrices G1, G2 for L(X) = i[H,X] + L_{R, gam_vec}(X)."""
    N = len(R)
    d_out = [sum(R[i][j] for j in range(N) if j != i) for i in range(N)]

    def L_op(X):
        res = mat_smul(QI_UNIT, mat_sub(mat_mul(H, X), mat_mul(X, H)))
        for a in range(N):
            for b in range(N):
                damp = -HALF * (d_out[a] + d_out[b])
                if a != b:
                    damp = damp - HALF * (gam_vec[a] + gam_vec[b])
                val = res[a][b] + QI(damp) * X[a][b]
                if a == b:
                    s = Q0
                    for j in range(N):
                        if j != a and R[a][j] != ZERO:
                            s = s + QI(R[a][j]) * X[j][j]
                    val = val + s
                res[a][b] = val
        return res

    def Gam(X, Y):
        Xh = mat_adj(X)
        return mat_smul(HALF, mat_sub(mat_sub(L_op(mat_mul(Xh, Y)), mat_mul(L_op(Xh), Y)),
                                      mat_mul(Xh, L_op(Y))))

    basis = []
    for a in range(N):
        for b in range(N):
            E = mat_zeros(N)
            E[a][b] = Q1
            basis.append(E)
    d = N * N
    LE = [L_op(E) for E in basis]
    G1 = mat_zeros(d * N)
    G2 = mat_zeros(d * N)
    for p in range(d):
        for q in range(p, d):
            g1 = Gam(basis[p], basis[q])
            g2 = mat_smul(HALF, mat_sub(mat_sub(L_op(g1), Gam(LE[p], basis[q])),
                                        Gam(basis[p], LE[q])))
            for i in range(N):
                for j in range(N):
                    G1[p*N + i][q*N + j] = g1[i][j]
                    G2[p*N + i][q*N + j] = g2[i][j]
                    if p != q:
                        G1[q*N + j][p*N + i] = g1[i][j].conj()
                        G2[q*N + j][p*N + i] = g2[i][j].conj()
    return G1, G2


def build_zeno_master_qi(R, H, c_vec):
    """Exact Universal Coherent Zeno Master Equation matrices (G1_m, A_zeno) over Q(i)
    on D U O_slow^ker."""
    N = len(R)
    d_out = [sum(R[i][j] for j in range(N) if j != i) for i in range(N)]
    modes = [(a, a, w) for a in range(N) for w in range(N)]
    for a in range(N):
        for b in range(N):
            if a == b:
                continue
            for w in range(N):
                if w != b and R[w][b] == ZERO:
                    modes.append((a, b, w))
    Mdim = len(modes)
    ab_list = sorted(set((a, b) for a, b, w in modes))
    ab_idx = {ab: i for i, ab in enumerate(ab_list)}

    def L_R(X):
        res = mat_zeros(N)
        for a in range(N):
            for b in range(N):
                val = QI(-HALF * (d_out[a] + d_out[b])) * X[a][b]
                if a == b:
                    for j in range(N):
                        if j != a and R[a][j] != ZERO:
                            val = val + QI(R[a][j]) * X[j][j]
                res[a][b] = val
        return res

    def L_RH(X):
        return mat_add(mat_smul(QI_UNIT, mat_sub(mat_mul(H, X), mat_mul(X, H))), L_R(X))

    def Gam_R(X, Y):
        Xh = mat_adj(X)
        return mat_smul(HALF, mat_sub(mat_sub(L_R(mat_mul(Xh, Y)), mat_mul(L_R(Xh), Y)),
                                      mat_mul(Xh, L_R(Y))))

    E_mats = []
    LE_mats = []
    for (a, b) in ab_list:
        E = mat_zeros(N)
        E[a][b] = Q1
        E_mats.append(E)
        LE_mats.append(L_RH(E))
    nab = len(ab_list)
    G1_ab = [[None]*nab for _ in range(nab)]
    G2_ab = [[None]*nab for _ in range(nab)]
    for p in range(nab):
        for q in range(p, nab):
            g1 = Gam_R(E_mats[p], E_mats[q])
            g2 = mat_smul(HALF, mat_sub(mat_sub(L_RH(g1), Gam_R(LE_mats[p], E_mats[q])),
                                        Gam_R(E_mats[p], LE_mats[q])))
            G1_ab[p][q] = g1
            G2_ab[p][q] = g2
            if p != q:
                G1_ab[q][p] = mat_adj(g1)
                G2_ab[q][p] = mat_adj(g2)

    G1_m = mat_zeros(Mdim)
    G2_m = mat_zeros(Mdim)
    for i1, (a1, b1, w1) in enumerate(modes):
        p = ab_idx[(a1, b1)]
        for i2, (a2, b2, w2) in enumerate(modes):
            q = ab_idx[(a2, b2)]
            G1_m[i1][i2] = G1_ab[p][q][w1][w2]
            G2_m[i1][i2] = G2_ab[p][q][w1][w2]

    Pen_m = mat_zeros(Mdim)
    for a in range(N):
        others = [b for b in range(N) if b != a]
        m = N - 1
        M_a = [[QUARTER * c_vec[a] * c_vec[a] for _ in range(m)] for _ in range(m)]
        for ib, b in enumerate(others):
            M_a[ib][ib] = M_a[ib][ib] + QUARTER * (c_vec[b] * c_vec[b] + TWO * c_vec[a] * c_vec[b])
        C_a = mat_zeros(m, Mdim)
        for idx, (a2, b2, w2) in enumerate(modes):
            for ib, b in enumerate(others):
                def f_of(i_v):
                    t1 = Q0
                    if w2 == b2:
                        if i_v == a2:
                            t1 = t1 + H[a][i_v]
                        if i_v == a:
                            t1 = t1 - H[i_v][a2]
                    t2 = Q0
                    if a == a2:
                        if i_v == w2:
                            t2 = t2 - H[b2][i_v]
                        if i_v == b2:
                            t2 = t2 + H[i_v][w2]
                    return t1 + t2
                val = QI(ZERO, QUARTER) * (QI(c_vec[a]) * f_of(a) - QI(c_vec[b]) * f_of(b))
                if not val.is_zero():
                    C_a[ib][idx] = val
        Minv_C = solve_linear_real(M_a, C_a)
        Pen_a = mat_mul(mat_adj(C_a), Minv_C)
        Pen_m = mat_add(Pen_m, Pen_a)

    A_zeno = mat_sub(G2_m, Pen_m)
    return G1_m, A_zeno


def run_suite_4():
    """Suite 4: Universal Coherent Quantum Zeno Master Equation in exact Q(i)."""
    kn_certs = {}
    for N in [2, 3, 4, 5, 6]:
        R = [[ZERO if i == j else Fraction(1, N) for j in range(N)] for i in range(N)]
        for h in [HALF, ONE]:
            H = [[Q0 if i == j else QI(h) for j in range(N)] for i in range(N)]
            G1_z, A_z = build_zeno_master_qi(R, H, [ONE]*N)
            kap_exact = Fraction(N + 2, 2 * N) - Fraction(N * N * N, 2 * (N + 2)) * h * h
            in_eq = hermitian_ldlt_inertia(mat_sub(A_z, mat_smul(kap_exact, G1_z)))
            in_hi = hermitian_ldlt_inertia(mat_sub(A_z, mat_smul(kap_exact + Fraction(1, 100000), G1_z)))
            assert in_eq[2] == 0 and in_hi[2] > 0, f"K_{N} h={h} Zeno law mismatch!"
            kn_certs[f"K{N}_h{h}"] = str(kap_exact)

    # K_3 single-edge H_01 (-1/2) & Spectator-Dephasing Shielding c=(1,1,10)
    R3 = [[ZERO if i == j else Fraction(1, 3) for j in range(3)] for i in range(3)]
    H01 = [[Q0, Q1, Q0], [Q1, Q0, Q0], [Q0, Q0, Q0]]
    G1_u, A_u = build_zeno_master_qi(R3, H01, [ONE, ONE, ONE])
    assert hermitian_ldlt_inertia(mat_sub(A_u, mat_smul(-HALF, G1_u)))[2] == 0
    assert hermitian_ldlt_inertia(mat_sub(A_u, mat_smul(-HALF + Fraction(1, 10000), G1_u)))[2] > 0
    G1_sh, A_sh = build_zeno_master_qi(R3, H01, [ONE, ONE, Fraction(10)])
    assert hermitian_ldlt_inertia(mat_sub(A_sh, mat_smul(Fraction(-408, 1000), G1_sh)))[2] == 0
    assert hermitian_ldlt_inertia(mat_sub(A_sh, mat_smul(Fraction(-407, 1000), G1_sh)))[2] > 0

    # Asymmetric P_3 + Complex Peierls H (with O_slow^ker) vs Full 27x27 Q(i) Choi at gam=500
    R_p3a = [[ZERO, Fraction(3, 2), ZERO], [Fraction(7, 10), ZERO, Fraction(11, 10)], [ZERO, Fraction(9, 10), ZERO]]
    H_p3c = [
        [QI(HALF), QI(Fraction(4, 5), Fraction(3, 5)), Q0],
        [QI(Fraction(4, 5), Fraction(-3, 5)), QI(Fraction(-1, 5)), QI(Fraction(2, 5), Fraction(-1, 2))],
        [Q0, QI(Fraction(2, 5), Fraction(1, 2)), QI(Fraction(1, 10))],
    ]
    c_p3 = [Fraction(6, 5), Fraction(7, 10), Fraction(23, 10)]
    G1_pz, A_pz = build_zeno_master_qi(R_p3a, H_p3c, c_p3)
    assert hermitian_ldlt_inertia(mat_sub(A_pz, mat_smul(Fraction(-305, 1000), G1_pz)))[2] == 0
    assert hermitian_ldlt_inertia(mat_sub(A_pz, mat_smul(Fraction(-304, 1000), G1_pz)))[2] > 0
    G1_f, G2_f = build_full_choi_qi(R_p3a, H_p3c, [Fraction(500) * c for c in c_p3])
    assert hermitian_ldlt_inertia(mat_sub(G2_f, mat_smul(Fraction(-304, 1000), G1_f)))[2] == 0
    assert hermitian_ldlt_inertia(mat_sub(G2_f, mat_smul(Fraction(-303, 1000), G1_f)))[2] > 0

    # Non-Edge Zeno Dichotomy:
    # (a) Distance-2 Hard Zeno Wall on P_3 + h*H_02: exact wall h_wall^2 = 15/32!
    R_p3 = [[ZERO, ONE, ZERO], [ONE, ZERO, ONE], [ZERO, ONE, ZERO]]
    H_02 = [[Q0, Q0, Q1], [Q0, Q0, Q0], [Q1, Q0, Q0]]
    G1_ne0, G2_ne0 = build_full_choi_qi(R_p3, H_02, [ZERO, ZERO, ZERO])
    assert hermitian_ldlt_inertia(mat_sub(G2_ne0, mat_smul(Fraction(3, 10), G1_ne0)))[2] == 0
    assert hermitian_ldlt_inertia(mat_sub(G2_ne0, mat_smul(Fraction(31, 100), G1_ne0)))[2] > 0
    G1_ne100, G2_ne100 = build_full_choi_qi(R_p3, H_02, [Fraction(100), Fraction(100), Fraction(100)])
    assert hermitian_ldlt_inertia(mat_sub(G2_ne100, mat_smul(Fraction(-100), G1_ne100)))[2] > 0
    G1_nez, A_nez = build_zeno_master_qi(R_p3, H_02, [ONE, ONE, ONE])
    assert hermitian_ldlt_inertia(mat_sub(A_nez, mat_smul(Fraction(-1000000), G1_nez)))[2] > 0
    # Bracket exact h_wall^2 = 15/32: below (13693/20000) is finite, above (34233/50000) is -inf
    h_lo, h_hi = Fraction(13693, 20000), Fraction(34233, 50000)
    assert h_lo * h_lo < Fraction(15, 32) < h_hi * h_hi
    H_lo = [[Q0, Q0, QI(h_lo)], [Q0, Q0, Q0], [QI(h_lo), Q0, Q0]]
    H_hi = [[Q0, Q0, QI(h_hi)], [Q0, Q0, Q0], [QI(h_hi), Q0, Q0]]
    G1_wlo, A_wlo = build_zeno_master_qi(R_p3, H_lo, [ONE, ONE, ONE])
    G1_whi, A_whi = build_zeno_master_qi(R_p3, H_hi, [ONE, ONE, ONE])
    assert hermitian_ldlt_inertia(mat_sub(A_wlo, mat_smul(Fraction(-1000000), G1_wlo)))[2] == 0
    assert hermitian_ldlt_inertia(mat_sub(A_whi, mat_smul(Fraction(-1000000), G1_whi)))[2] == 2

    # Exact 2x2 ker(G1) interference block on {e_(0,0,2), e_(0,2,0)} at h=1: [[-1/60, 4/15], [4/15, -1/60]]
    p3_modes = [(a, a, w) for a in range(3) for w in range(3)] + [
        (a, b, w) for a in range(3) for b in range(3) if a != b
        for w in range(3) if w != b and R_p3[w][b] == ZERO
    ]
    i002, i020 = p3_modes.index((0, 0, 2)), p3_modes.index((0, 2, 0))
    assert A_nez[i002][i002] == QI(Fraction(-1, 60)) and A_nez[i020][i020] == QI(Fraction(-1, 60))
    assert A_nez[i002][i020] == QI(Fraction(4, 15)) and A_nez[i020][i002] == QI(Fraction(4, 15))

    # (b) Distance-3 Zero-Threshold Instantaneous Catastrophe on P_4 + (1/1000)*H_03 (Zeno & finite gam=10)
    R_p4 = [[ZERO]*4 for _ in range(4)]
    for i in range(3):
        R_p4[i][i + 1] = ONE
        R_p4[i + 1][i] = ONE
    h_tiny = Fraction(1, 1000)
    H_03 = [[Q0]*4 for _ in range(4)]
    H_03[0][3] = QI(h_tiny)
    H_03[3][0] = QI(h_tiny)
    G1_p4, A_p4 = build_zeno_master_qi(R_p4, H_03, [ONE, ONE, ONE, ONE])
    p4_neg = hermitian_ldlt_inertia(mat_sub(A_p4, mat_smul(Fraction(-1000000), G1_p4)))[2]
    assert p4_neg == 4
    G1_p4f, G2_p4f = build_full_choi_qi(R_p4, H_03, [Fraction(10)]*4)
    p4_fin_neg = hermitian_ldlt_inertia(mat_sub(G2_p4f, mat_smul(Fraction(-1000000), G1_p4f)))[2]
    assert p4_fin_neg == 4

    # (c) Distance-2 non-edge on diameter-3 graph P_4 + (1/1000)*H_02: zero-threshold O_slow^ker catastrophe!
    H_p4_02 = [[Q0]*4 for _ in range(4)]
    H_p4_02[0][2] = QI(h_tiny)
    H_p4_02[2][0] = QI(h_tiny)
    G1_p4_02, A_p4_02 = build_zeno_master_qi(R_p4, H_p4_02, [ONE, ONE, ONE, ONE])
    p4_02_zeno_neg = hermitian_ldlt_inertia(mat_sub(A_p4_02, mat_smul(Fraction(-1000000), G1_p4_02)))[2]
    assert p4_02_zeno_neg == 2
    G1_p4_02f, G2_p4_02f = build_full_choi_qi(R_p4, H_p4_02, [Fraction(10)]*4)
    p4_02_fin_neg = hermitian_ldlt_inertia(mat_sub(G2_p4_02f, mat_smul(Fraction(-1000000), G1_p4_02f)))[2]
    assert p4_02_fin_neg == 8

    return {
        "suite4_status": "PASS",
        "kn_all_to_all_exact": kn_certs,
        "k3_single_edge_unif": "-1/2",
        "k3_spectator_shield_c1_1_10_bracket": "(-408/1000, -407/1000)",
        "p3_cplx_zeno_bracket": "(-305/1000, -304/1000)",
        "p3_nonedge_h02_gam0_kcb": "3/10",
        "p3_nonedge_h02_gam100_lt_minus100": True,
        "p3_dist2_wall_h2_exact": "15/32",
        "p4_dist3_h_1e_3_zeno_and_gam10_neg": [p4_neg, p4_fin_neg],
        "p4_dist2_h02_1e_3_zeno_and_gam10_neg": [p4_02_zeno_neg, p4_02_fin_neg],
    }


def build_F4_exact():
    long_r = []
    for i in range(4):
        for j in range(i + 1, 4):
            for s1 in (-2, 2):
                for s2 in (-2, 2):
                    v = [0, 0, 0, 0]
                    v[i] = s1
                    v[j] = s2
                    long_r.append(tuple(v))
    short_r = []
    for i in range(4):
        for s in (-2, 2):
            v = [0, 0, 0, 0]
            v[i] = s
            short_r.append(tuple(v))
    for s0 in (-1, 1):
        for s1 in (-1, 1):
            for s2 in (-1, 1):
                for s3 in (-1, 1):
                    short_r.append((s0, s1, s2, s3))
    roots = long_r + short_r
    assert len(roots) == 48
    A_LL = [[0]*48 for _ in range(48)]
    A_SS60 = [[0]*48 for _ in range(48)]
    A_SS90 = [[0]*48 for _ in range(48)]
    A_LS = [[0]*48 for _ in range(48)]
    A_SL = [[0]*48 for _ in range(48)]
    for i in range(48):
        for j in range(48):
            if i == j:
                continue
            dot = sum(roots[i][k] * roots[j][k] for k in range(4))
            if i < 24 and j < 24 and dot == 4:
                A_LL[i][j] = 1
            elif i >= 24 and j >= 24 and dot == 2:
                A_SS60[i][j] = 1
            elif i >= 24 and j >= 24 and dot == 0:
                A_SS90[i][j] = 1
            elif i < 24 and j >= 24 and dot == 4:
                A_LS[i][j] = 1
            elif i >= 24 and j < 24 and dot == 4:
                A_SL[i][j] = 1
    return roots, A_LL, A_SS60, A_SS90, A_LS, A_SL


def build_classical_S_cl(R, w):
    """Exact 14x14 rational bare and 2-hop Schur-complemented classical curvature matrices at vertex w."""
    N = len(R)
    R2 = [[sum(R[i][m] * R[m][j] for m in range(N)) for j in range(N)] for i in range(N)]
    nbrs = [j for j in range(N) if j != w and R[w][j] > ZERO]
    m = len(nbrs)

    def cl_L(f):
        return [sum(R[i][j] * (f[j] - f[i]) for j in range(N) if j != i) for i in range(N)]

    def cl_G(f, g):
        return [HALF * sum(R[i][j] * (f[j] - f[i]) * (g[j] - g[i]) for j in range(N) if j != i) for i in range(N)]

    B_bare = [[ZERO]*m for _ in range(m)]
    for a in range(m):
        ea = [ONE if idx == nbrs[a] else ZERO for idx in range(N)]
        Lea = cl_L(ea)
        for b in range(a, m):
            eb = [ONE if idx == nbrs[b] else ZERO for idx in range(N)]
            Leb = cl_L(eb)
            g1 = cl_G(ea, eb)
            v = HALF * (cl_L(g1)[w] - cl_G(Lea, eb)[w] - cl_G(ea, Leb)[w])
            B_bare[a][b] = v
            B_bare[b][a] = v
    S_cl = [[B_bare[a][b] for b in range(m)] for a in range(m)]
    for k in range(N):
        if k == w or R[w][k] != ZERO or R2[w][k] == ZERO:
            continue
        akk = QUARTER * R2[w][k]
        # Exact Gamma_2^cl(e_a, e_k)(w) = -1/2 * R[w][a] * R[a][k] (verified directly on P_3 & F_4)
        vec = [-HALF * R[w][nbrs[a]] * R[nbrs[a]][k] for a in range(m)]
        for a in range(m):
            if vec[a] == ZERO:
                continue
            for b in range(m):
                if vec[b] != ZERO:
                    S_cl[a][b] = S_cl[a][b] - vec[a] * vec[b] / akk
    return B_bare, S_cl, nbrs


def run_suite_5():
    """Suite 5: Exact 48-vertex W(F_4) RG Bridge Coherent Zeno certification."""
    roots, A_LL, A_SS60, A_SS90, A_LS, A_SL = build_F4_exact()
    n_ss90_edges = 0
    n_dist3_nonedges = 0
    A_tot = [[A_LL[i][j] + A_SS60[i][j] + A_LS[i][j] + A_SL[i][j] for j in range(48)] for i in range(48)]
    A_tot2 = [[sum(A_tot[i][k] * A_tot[k][j] for k in range(48)) for j in range(48)] for i in range(48)]
    for i in range(48):
        for j in range(48):
            if i == j:
                continue
            if A_SS90[i][j] == 1:
                assert A_tot[i][j] == 0 and A_tot2[i][j] == 5
                n_ss90_edges += 1
            if A_tot[i][j] == 0 and A_tot2[i][j] == 0:
                n_dist3_nonedges += 1
    assert n_ss90_edges == 24 * 6
    assert n_dist3_nonedges == 336  # 24 LL180 + 24 SS180 + 144 SL135 + 144 LS135

    # Explicit 4-root A_SS90 O_slow^ker zero-threshold catastrophe witness:
    # a=(1,1,1,1) in S, b=(-1,-1,1,1) in S, w=(2,2,0,0) in L => (a,b) in A_SS90, r_{wa}>0, r_{wb}=(R^2)_{wb}=0!
    ia = roots.index((1, 1, 1, 1))
    ib = roots.index((-1, -1, 1, 1))
    iw = roots.index((2, 2, 0, 0))
    assert A_SS90[ia][ib] == 1 and A_tot[iw][ia] == 1 and A_tot[iw][ib] == 0 and A_tot2[iw][ib] == 0

    pen_y = Fraction(463, 50)
    results = {}
    proj_cache = {}
    for pname, al, be in [("isotropic_1_1", ONE, ONE), ("tricritical_12_25o3", Fraction(12), Fraction(25, 3))]:
        R = [[HALF * (A_LL[i][j] + A_SS60[i][j]) + al * A_LS[i][j] + be * A_SL[i][j]
              for j in range(48)] for i in range(48)]
        for sname, w, A_intra, A_inter in [("L", 0, A_LL, A_LS), ("S", 24, A_SS60, A_SL)]:
            B_bare, S_cl, nbrs = build_classical_S_cl(R, w)
            u1 = [ONE if A_intra[w][j] == 1 else ZERO for j in nbrs]
            u2 = [ONE if A_inter[w][j] == 1 else ZERO for j in nbrs]

            def proj2(M14):
                out = [[ZERO, ZERO], [ZERO, ZERO]]
                for r_i, ur in enumerate((u1, u2)):
                    for c_i, uc in enumerate((u1, u2)):
                        s = ZERO
                        for a in range(len(nbrs)):
                            if ur[a] == ZERO:
                                continue
                            for b in range(len(nbrs)):
                                if uc[b] != ZERO:
                                    s += ur[a] * M14[a][b] * uc[b]
                        out[r_i][c_i] = s
                return out

            G2_bare = proj2(B_bare)
            G2_schur = proj2(S_cl)
            proj_cache[(pname, sname)] = (G2_bare, G2_schur)
            det_bare = G2_bare[0][0] * G2_bare[1][1] - G2_bare[0][1] * G2_bare[1][0]
            h2_bare = det_bare / (G2_bare[0][0] * pen_y)
            det_schur = G2_schur[0][0] * G2_schur[1][1] - G2_schur[0][1] * G2_schur[1][0]
            h2_schur = det_schur / (G2_schur[0][0] * pen_y)
            assert h2_schur > ZERO and h2_schur <= h2_bare
            results[f"{pname}_{sname}"] = {
                "G2_bare": [[str(x) for x in r] for r in G2_bare],
                "G2_schur": [[str(x) for x in r] for r in G2_schur],
                "h_RG_crit2_bare": str(h2_bare),
                "h_RG_crit2_schur": str(h2_schur),
            }

    assert results["isotropic_1_1_L"]["h_RG_crit2_bare"] == "120300/27317"
    assert results["isotropic_1_1_L"]["h_RG_crit2_schur"] == "38550/17131"
    assert results["tricritical_12_25o3_L"]["h_RG_crit2_bare"] == "180099000/699593"
    assert results["tricritical_12_25o3_S"]["h_RG_crit2_bare"] == "107881250/658849"
    assert results["tricritical_12_25o3_L"]["h_RG_crit2_schur"] == "8725669800/63732413"
    assert results["tricritical_12_25o3_S"]["h_RG_crit2_schur"] == "3500663750/61674841"

    # Exact 4x4 W(F_4)-invariant Cartan Hermitian thresholds (including G2_coh_jump cross-shell blocks!)
    def build_wf4_4x4(ML, MS, al, be, h_val):
        c1 = Fraction(6) * (be - HALF)
        c2 = -Fraction(6) * (al - HALF)
        p = pen_y * h_val * h_val
        return [
            [QI(ML[0][0]), QI(ML[0][1]), Q0, QI(ZERO, c1 * h_val)],
            [QI(ML[1][0]), QI(ML[1][1] - p), QI(ZERO, c2 * h_val), Q0],
            [Q0, QI(ZERO, -c2 * h_val), QI(MS[0][0]), QI(MS[0][1])],
            [QI(ZERO, -c1 * h_val), Q0, QI(MS[1][0]), QI(MS[1][1] - p)],
        ]

    wf4_4x4_certs = {}
    for pname, al, be, lo_b, hi_b, lo_s, hi_s in [
        ("isotropic_1_1", ONE, ONE, Fraction(206, 100), Fraction(207, 100), Fraction(146, 100), Fraction(147, 100)),
        ("tricritical_12_25o3", Fraction(12), Fraction(25, 3), Fraction(1020, 100), Fraction(1021, 100), Fraction(588, 100), Fraction(589, 100)),
    ]:
        ML_b, ML_s = proj_cache[(pname, "L")]
        MS_b, MS_s = proj_cache[(pname, "S")]
        assert hermitian_ldlt_inertia(build_wf4_4x4(ML_b, MS_b, al, be, lo_b))[2] == 0
        assert hermitian_ldlt_inertia(build_wf4_4x4(ML_b, MS_b, al, be, hi_b))[2] > 0
        assert hermitian_ldlt_inertia(build_wf4_4x4(ML_s, MS_s, al, be, lo_s))[2] == 0
        assert hermitian_ldlt_inertia(build_wf4_4x4(ML_s, MS_s, al, be, hi_s))[2] > 0
        wf4_4x4_certs[pname] = {
            "h_bare_bracket": f"({lo_b}, {hi_b})",
            "h_schur_bracket": f"({lo_s}, {hi_s})",
        }

    return {
        "suite5_status": "PASS",
        "ss90_dist2_non_edge_pairs": n_ss90_edges,
        "ss90_oslow_witness_verified": True,
        "dist3_zero_threshold_non_edge_pairs": n_dist3_nonedges,
        "wf4_2x2_single_shell": results,
        "wf4_4x4_global_brackets": wf4_4x4_certs,
    }


def run_suite_6_ast_audit():
    """Suite 6: Strict AST Zero-Float Self-Audit."""
    src_path = Path(__file__).resolve()
    src = src_path.read_text(encoding="utf-8")
    tree = ast.parse(src)
    banned_imports = {"math", "cmath", "numpy", "scipy", "mpmath", "decimal", "sympy"}
    banned_calls = {"float", "complex"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Float/complex literal found at line {node.lineno}: {node.value!r}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_imports:
                    raise AssertionError(f"Banned import {alias.name} at line {node.lineno}")
        if isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in banned_imports:
                raise AssertionError(f"Banned from-import {node.module} at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in banned_calls:
                raise AssertionError(f"Banned call {node.func.id}() at line {node.lineno}")
    return {"suite6_status": "ZERO_FLOAT_AST_CLEAN"}


def main():
    s1 = run_suite_1()
    print("Suite 1 PASS:", json.dumps(s1))
    s2 = run_suite_2()
    print("Suite 2 PASS:", json.dumps(s2))
    s3 = run_suite_3()
    print("Suite 3 PASS:", json.dumps(s3))
    s4 = run_suite_4()
    print("Suite 4 PASS:", json.dumps(s4))
    s5 = run_suite_5()
    print("Suite 5 PASS:", json.dumps(s5))
    s6 = run_suite_6_ast_audit()
    print("Suite 6 PASS:", json.dumps(s6))

    payload = {
        "paper_id": "ARR-2026-6CP940BKE88ET8R2",
        "cycle": 26,
        "suite1": s1,
        "suite2": s2,
        "suite3": s3,
        "suite4": s4,
        "suite5": s5,
        "suite6": s6,
    }
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    master_sha256 = hashlib.sha256(canonical).hexdigest()
    payload["master_sha256"] = master_sha256

    out_path = Path(__file__).resolve().parent / "c26_exact_certificate.json"
    out_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"ALL 6 SUITES PASS | ZERO_FLOAT_AST_CLEAN | master_sha256={master_sha256}")


if __name__ == "__main__":
    main()
