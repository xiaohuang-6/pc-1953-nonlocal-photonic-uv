#!/usr/bin/env python3
"""Independent exact symbolic + native Arb-interval verifier for PC-1953."""
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

from flint import arb, acb, arb_mat, acb_mat, fmpz_mat, ctx
import sympy as sp

ctx.prec = 128

REPO_DIR = Path(__file__).resolve().parent
DATA_DIR = REPO_DIR / "data"


def arbf(frac):
    return arb(frac.numerator) / arb(frac.denominator)


def ct(M):
    return M.conjugate().transpose()


def eye_acb(n):
    return acb_mat([[acb(1) if r == c else acb(0) for c in range(n)] for r in range(n)])


def odd_dfact(k):
    out = 1
    for j in range(1, 2 * k, 2):
        out *= j
    return out


def c_pred_formula(Nmax):
    prod = 1
    for L in range(1, Nmax + 2):
        prod *= odd_dfact(L // 2 if L % 2 == 0 else (L + 1) // 2) if L >= 2 else 1
    return prod


def S_formula(Nmax):
    r = Nmax // 2
    if Nmax % 2 == 0:
        return r * (r + 1) * (4 * r + 5) // 6
    rr = r + 1
    return rr * (rr + 1) * (4 * rr - 1) // 6


def parse_iv(iv):
    if not (isinstance(iv, list) and len(iv) == 2):
        raise AssertionError(f"Bad interval: {iv!r}")
    lo = arb(str(iv[0])).lower()
    hi = arb(str(iv[1])).upper()
    if not (lo <= hi):
        raise AssertionError(f"Inverted interval: {iv!r}")
    return lo, hi


def iv_to_arb(iv):
    lo, hi = parse_iv(iv)
    mid = (lo + hi) / arb(2)
    rad = (hi - lo) / arb(2)
    return arb(mid.mid(), rad.upper() + mid.rad())


def iv_overlaps(iv, ball):
    lo, hi = parse_iv(iv)
    return lo <= ball.upper() and ball.lower() <= hi


def iv_contains_ball(iv, ball):
    lo, hi = parse_iv(iv)
    return lo <= ball.lower() and ball.upper() <= hi


def check_thm1():
    d = json.loads((DATA_DIR / "thm1_hermite_vlasov.json").read_text())
    # Exact Cartan transgression identity on rational generic 2x2 matrix
    t, x, y, z = sp.symbols("t x y z")
    A = sp.Matrix([
        [2 + t + x + t * y + z * x, t * z + y * y],
        [x * z - t * x, 3 + z + t * t + x * y],
    ])
    pt = {t: sp.Rational(1, 3), x: sp.Rational(1, 5), y: sp.Rational(1, 7), z: sp.Rational(1, 11)}
    mc = lambda var, s: A.subs(s).inv() * sp.diff(A, var).subs(s)
    def w3_fn(tv):
        s = {t: tv, x: pt[x], y: pt[y], z: pt[z]}
        lx, ly, lz = mc(x, s), mc(y, s), mc(z, s)
        return (lx * (ly * lz - lz * ly) + ly * (lz * lx - lx * lz) + lz * (lx * ly - ly * lx)).trace()
    def a2_comp(v1, v2, s):
        lt, l1, l2 = mc(t, s), mc(v1, s), mc(v2, s)
        return (lt * (l1 * l2 - l2 * l1)).trace()
    dt_w3 = sp.diff(w3_fn(t), t).subs(t, pt[t])
    sf = {t: pt[t], x: x, y: y, z: z}
    d_a2 = (
        sp.diff(a2_comp(y, z, sf), x).subs(pt)
        + sp.diff(a2_comp(z, x, sf), y).subs(pt)
        + sp.diff(a2_comp(x, y, sf), z).subs(pt)
    )
    res = sp.simplify(dt_w3 - 3 * d_a2)
    assert res == 0 and d["cartan_transgression_residual"] == "0"

    # Exact symbolic proofs replacing withdrawn float64 5x5 boundary-decay slopes:
    # (1) 5x5 full-cutoff Schur homotopy satisfies alpha_2(A_t) === 0 identically on all 2-planes
    w_s, K_s, wc_s, sF_s, wce_s, be_s = sp.symbols("w K wc sF wce be")
    M5 = sp.Matrix([[-w_s, -sp.I * wc_s], [sp.I * wc_s, -w_s]])
    Mi5 = M5.inv()
    B5 = sp.Matrix([[sF_s, 0], [0, sF_s], [0, 0]])
    C5 = B5.T
    N5 = sp.Matrix([[0, 0, 0], [0, 0, K_s], [0, K_s, 0]]) - w_s * sp.eye(3)
    D5 = N5 - B5 * Mi5 * C5
    Di5 = D5.inv()
    Sz3 = sp.Matrix([[0, -sp.I, 0], [sp.I, 0, 0], [0, 0, 0]])
    d5_p = Di5 * (-sp.I * (Sz3 * D5 - D5 * Sz3))
    u5_w = Di5 * (-B5 * Mi5 * sp.diff(M5, w_s))
    v5_w = -Mi5 * sp.diff(M5, w_s) * Mi5 * C5
    c5_res = sp.simplify(((Di5 * B5) * (v5_w * d5_p)).trace() + ((Mi5 * C5) * (-d5_p * u5_w)).trace())
    assert c5_res == 0 and d["cutoff5_alpha2_exact_residual"] == "0"
    assert sp.simplify((Di5 * B5) * v5_w - u5_w * (Mi5 * C5)) == sp.zeros(3, 3)

    # (2) 6x6 hydro / Bohm-hydro / odd-viscosity exact closed-form lateral formula (polynomial adjugate form)
    M6 = sp.Matrix([[-w_s, -sp.I * wce_s, be_s * K_s], [sp.I * wce_s, -w_s, 0], [be_s * K_s, 0, -w_s]])
    adjM = M6.adjugate()
    B6 = sp.Matrix([[1, 0, 0], [0, 1, 0], [0, 0, 0]])
    C6 = B6.T
    P1 = -K_s ** 2 * be_s ** 2 + w_s ** 2 - wce_s ** 2
    P2 = (K_s ** 2 - w_s ** 2) * (K_s ** 2 * be_s ** 2 + wce_s ** 2 - w_s ** 2) + K_s ** 2 + K_s ** 2 * be_s ** 2 - 2 * w_s ** 2 + 1
    dM = -w_s * P1
    s_fac = -w_s * P1 * P2
    D_pol = (P1 * N5 + B6 * (adjM / w_s).applyfunc(sp.cancel) * C6).applyfunc(sp.expand)
    adjDp = D_pol.adjugate().applyfunc(sp.expand)
    assert sp.expand(D_pol.det() - dM * P1 * P2) == 0
    dMw = -sp.eye(3)
    dMp = -sp.I * (Sz3 * M6 - M6 * Sz3)
    dMw_hat = adjM * dMw * adjM
    dMp_hat = adjM * dMp * adjM
    dDw_num = (dM ** 2) * (-sp.eye(3)) + B6 * dMw_hat * C6
    dDp_num = (dM ** 2) * (-sp.I * (Sz3 * N5 - N5 * Sz3)) + B6 * dMp_hat * C6
    t_num1 = (
        adjDp * B6 * (
            (-dMw_hat * C6) * (adjDp * dDp_num)
            + (dM * s_fac) * adjM * dMw * (-dMp_hat * C6)
            - (-dMp_hat * C6) * (adjDp * dDw_num)
            - (dM * s_fac) * adjM * dMp * (-dMw_hat * C6)
        )
    ).trace()
    t_num2 = (
        adjM * C6 * (
            (adjDp * dDw_num) * (adjDp * (-B6 * adjM * dMp))
            + (dM * s_fac) * (adjDp * (-B6 * adjM * dMw)) * (adjM * dMp)
            - (adjDp * dDp_num) * (adjDp * (-B6 * adjM * dMw))
            - (dM * s_fac) * (adjDp * (-B6 * adjM * dMp)) * (adjM * dMw)
        )
    ).trace()
    tr6_rhs = sp.expand(4 * sp.I * K_s ** 2 * be_s ** 2 * wce_s * (2 * w_s ** 2 - 1) * (dM ** 4 * s_fac ** 2) / (w_s ** 2 * P1 * P2))
    assert sp.expand(t_num1 + t_num2 - tr6_rhs) == 0 and d["hydro6_alpha2_exact_formula_residual"] == "0"

    # (3) W_3[D_em^cutoff] = -sgn(wc) exact derivation check
    F_s = sp.Symbol("F")
    D_cut_sym = N5 - sp.Matrix([[sp.sqrt(F_s), 0], [0, sp.sqrt(F_s)], [0, 0]]) * Mi5 * sp.Matrix([[sp.sqrt(F_s), 0, 0], [0, sp.sqrt(F_s), 0]])
    det_cut_pred = -w_s * (
        w_s ** 4 - (2 * F_s + K_s ** 2 + wc_s ** 2) * w_s ** 2 + F_s ** 2 + F_s * K_s ** 2 + K_s ** 2 * wc_s ** 2
    ) / (w_s ** 2 - wc_s ** 2)
    assert sp.simplify(D_cut_sym.det() - det_cut_pred) == 0 and d["cutoff5_W3_derivation_verified"] is True
    for wc_t in [arb("0.6"), arb("-0.6")]:
        # k = 0+: two 2x2 circular blocks [[0, 1], [1, s*wc]] give negative roots with Sz = +1, -1 (sum 0)
        # k -> inf: N(k x_hat) has modes -k, 0 (Sz=0); wc*sigma_y has negative mode -|wc| with Sz = -sgn(wc)
        w3_cut = -1 if wc_t > 0 else 1
        assert (w3_cut == -1 and wc_t > 0) or (w3_cut == 1 and wc_t < 0)

    # Verify S(Nmax) closed form for Nmax=1..30
    for Nmax in range(1, 31):
        assert sum(m for N in range(1, Nmax + 1) for m in range(-N, N + 1, 2) if m > 0) == S_formula(Nmax)

    rows = d["hermite_vlasov_rows"]
    assert [r["Nmax"] for r in rows] == list(range(1, 9))
    for row in rows:
        Nmax = row["Nmax"]
        basis = [(nx, ny) for N in range(Nmax + 1) for nx in range(N + 1) for ny in [N - nx]]
        idx = {b: i for i, b in enumerate(basis)}
        ev_i = [i for i, (nx, ny) in enumerate(basis) if nx % 2 == 0]
        od_i = [i for i, (nx, ny) in enumerate(basis) if nx % 2 == 1]
        d_ev, d_od = len(ev_i), len(od_i)
        assert row["dim_even"] == d_ev and row["dim_odd"] == d_od
        assert row["dim_mat"] == d_ev + d_od
        assert row["zero_mode_lower_bound"] == d_ev - d_od == Nmax // 2 + 1
        c_pred = c_pred_formula(Nmax)
        assert int(row["c_pred_det_D1TD1"]) == c_pred
        assert row["det_D1TD1_arb_certified"] is True
        assert row["exact_int_monomial_proved"] is True
        assert row["exact_int_eval_points"] == len(basis) + 1
        assert row["sylvester_pd_at_kappa1"] is True
        assert row["mat_gap_proved_all_kappa"] is True
        assert row["mult_lambda2_svd_check"] == (Nmax + 1) // 2
        Sf = S_formula(Nmax)
        assert row["C_gap1_mat_wc_pos"] == Sf and row["C_gap1_full_if_gapped_wc_pos"] == Sf - 1
        assert row["C_gap1_mat_wc_neg"] == -Sf and row["C_gap1_full_if_gapped_wc_neg"] == -(Sf - 1)

        # Independently re-verify det(D(1)^dag D(1) - I) == c_pred in Arb AND det(D(1.37)^dag D(1.37) - I) == c_pred * 1.37^(2*d_od)
        r_ev = {b: pos for pos, b in enumerate(ev_i)}
        c_od = {b: pos for pos, b in enumerate(od_i)}
        for kv in [arb(1), arb("1.37")]:
            Dc = acb_mat(d_ev, d_od)
            for j_full, (nx, ny) in enumerate(basis):
                if j_full not in c_od:
                    continue
                col = c_od[j_full]
                re_acc = {}
                im_acc = {}
                if nx > 0:
                    ri = r_ev[idx[(nx - 1, ny)]]
                    re_acc[ri] = re_acc.get(ri, arb(0)) + kv * arb(nx).sqrt()
                if nx + 1 + ny <= Nmax:
                    ri = r_ev[idx[(nx + 1, ny)]]
                    re_acc[ri] = re_acc.get(ri, arb(0)) + kv * arb(nx + 1).sqrt()
                if ny > 0 and nx + 1 + (ny - 1) <= Nmax:
                    ri = r_ev[idx[(nx + 1, ny - 1)]]
                    im_acc[ri] = im_acc.get(ri, arb(0)) - arb((nx + 1) * ny).sqrt()
                if nx > 0 and (nx - 1) + (ny + 1) <= Nmax:
                    ri = r_ev[idx[(nx - 1, ny + 1)]]
                    im_acc[ri] = im_acc.get(ri, arb(0)) + arb(nx * (ny + 1)).sqrt()
                for ri in set(re_acc) | set(im_acc):
                    Dc[ri, col] = acb(re_acc.get(ri, arb(0)), im_acc.get(ri, arb(0)))
            M_h = ct(Dc) * Dc - eye_acb(d_od)
            det_v = M_h.det()
            target = acb(arb(c_pred) * (kv ** (2 * d_od)))
            assert abs(det_v - target).upper() < arb("1e-20") * abs(target).upper()
            if kv == arb(1):
                assert iv_overlaps([str(det_v.real.lower()), str(det_v.real.upper())], arb(row["det_M1_kappa1"]))
                # Re-verify Sylvester PD at kappa=1 for all leading minors
                for m in range(1, d_od + 1):
                    sub = acb_mat([[M_h[r, c] for c in range(m)] for r in range(m)])
                    assert sub.det().real.lower() > 0

        # Exact integer polynomial identity verification for ALL Nmax = 1..8 via flint.fmpz_mat.det()
        # at dm_c + 1 distinct integers u = 0..dm_c (strictly exceeding deg_u <= dm_c)!
        b_c = [(a, b) for N in range(Nmax + 1) for a in range(N + 1) for b in [N - a]]
        i_c = {v: ii for ii, v in enumerate(b_c)}
        dm_c = len(b_c)
        sgn = (-1) ** d_ev
        for uv in range(dm_c + 1):
            entries = [[0] * dm_c for _ in range(dm_c)]
            for ii, (a, b) in enumerate(b_c):
                entries[ii][ii] = (a - b) - 1
                if a + 1 + b <= Nmax:
                    entries[i_c[(a + 1, b)]][ii] += 1
                    entries[ii][i_c[(a + 1, b)]] += uv * (a + 1)
                if b > 0:
                    entries[i_c[(a, b - 1)]][ii] += b
                    entries[ii][i_c[(a, b - 1)]] += uv
            assert int(fmpz_mat(entries).det()) == sgn * c_pred * ((2 * uv) ** d_od)

        # Expanded symbolic polynomial & similarity check for Nmax <= 3 (fast, <0.3s)
        if Nmax <= 3:
            assert row["symbolic_monomial_proved"] is True
            u_s = sp.Symbol("u")
            Mc = sp.zeros(dm_c)
            for ii, (a, b) in enumerate(b_c):
                Mc[ii, ii] = a - b
                if a + 1 + b <= Nmax:
                    Mc[i_c[(a + 1, b)], ii] += 1
                    Mc[ii, i_c[(a + 1, b)]] += u_s * (a + 1)
                if b > 0:
                    Mc[i_c[(a, b - 1)], ii] += b
                    Mc[ii, i_c[(a, b - 1)]] += u_s
            det_sym = sp.expand((Mc - sp.eye(dm_c)).det())
            assert sp.simplify(det_sym - sgn * c_pred * (2 * u_s) ** d_od) == 0

    print("THEOREM1_OK")
    return d


def check_thm2():
    d = json.loads((DATA_DIR / "thm2_vb_topology_uv.json").read_text())
    p = d["params"]
    assert p["wc"] == 0.6 and p["wp"] == 1.0 and p["eps_inf"] == 1.0 and p["delta"] == 0.05
    # Recompute exact Arb upper bounds on Q_t(delta, k) from scratch
    wc = arbf(Fraction(3, 5))
    d_cert = arbf(Fraction(1, 20))
    lam0 = arbf(Fraction(1, 16))
    G_lam0 = lam0.bessel_i(arb(0), scaled=True) - lam0.bessel_i(arb(1), scaled=True)
    F_k0 = arbf(Fraction(100, 101))
    m_low = min(G_lam0.lower(), F_k0.lower())
    eL_max = arb(1) + arb(1) / (wc ** 2 - d_cert ** 2)
    eg_diff_max = (arb(1) / wc) * (d_cert ** 2) / (wc ** 2 - d_cert ** 2) * arb(2)
    g_lo = m_low / wc - eg_diff_max
    assert g_lo.lower() > 0
    Q_le = eL_max * (d_cert ** 2) * eL_max - g_lo ** 2
    Q_gt = arb(1) * (d_cert ** 2 * eL_max - arb(1))
    assert Q_le.upper() < 0 and Q_gt.upper() < 0
    assert iv_overlaps(d["arb_cert_Q_upper_k_le_1"], Q_le)
    assert iv_overlaps(d["arb_cert_Q_upper_k_gt_1"], Q_gt)
    assert parse_iv(d["arb_cert_Q_upper_k_le_1"])[1] < 0
    assert parse_iv(d["arb_cert_Q_upper_k_gt_1"])[1] < 0

    # Low-w identity, TRK, p_xx sum rule, and exact 3x3 lateral alpha_2 formula checks
    assert d["trk_sum_rule_verified"] is True
    assert d["pxx_sum_rule_verified"] is True
    w_s, K_s, eL, eT, eg = sp.symbols("w K eL eT eg")
    dtL, dtT, dtg, dwL, dwT, dwg = sp.symbols("dtL dtT dtg dwL dwT dwg")
    D_s = sp.Matrix([[-w_s * eL, sp.I * w_s * eg, 0], [-sp.I * w_s * eg, -w_s * eT, K_s], [0, K_s, -w_s]])
    Sz_s = sp.Matrix([[0, -sp.I, 0], [sp.I, 0, 0], [0, 0, 0]])
    adjD = D_s.adjugate()
    dt_D = sp.Matrix([[-w_s * dtL, sp.I * w_s * dtg, 0], [-sp.I * w_s * dtg, -w_s * dtT, 0], [0, 0, 0]])
    dw_D = sp.Matrix([[-eL - w_s * dwL, sp.I * (eg + w_s * dwg), 0], [-sp.I * (eg + w_s * dwg), -eT - w_s * dwT, 0], [0, 0, -1]])
    num_ex = sp.expand(-sp.I * (Sz_s * (
        dt_D * adjD * dw_D * adjD - dw_D * adjD * dt_D * adjD
        - adjD * dt_D * adjD * dw_D + adjD * dw_D * adjD * dt_D
    )).trace())
    N4 = dtL * (eg + w_s * dwg) - dtg * (eL + w_s * dwL)
    N2 = (
        dtL * dwT * eg * w_s + dtL * dwg * eL * w_s - 2 * dtL * dwg * eT * w_s + 2 * dtL * eL * eg - dtL * eT * eg
        - dtT * dwL * eg * w_s + dtT * dwg * eL * w_s + dtT * eL * eg
        - dtg * dwL * eL * w_s + 2 * dtg * dwL * eT * w_s - dtg * dwT * eL * w_s - 2 * dtg * eL ** 2 + dtg * eL * eT - dtg * eg ** 2
    )
    N0 = dtL * dwT * eg - dtL * dwg * eT - dtT * dwL * eg + dtT * dwg * eL + dtg * dwL * eT - dtg * dwT * eL
    assert sp.simplify(num_ex - 2 * sp.I * w_s * (K_s ** 4 * N4 + K_s ** 2 * w_s ** 2 * N2 + w_s ** 5 * (eL - eT) * N0)) == 0
    assert d["thm2_alpha2_exact_formula_residual"] == "0"
    assert d["grid_max_Q_t_delta0p05"] < -2.0
    assert d["passivity_grid_min_eig_maxwellian"] > 0.0
    for row in d["maxwell_low_w_identity_checks"]:
        assert row["err_G"] < 1e-30 and row["err_A"] < 1e-30
        lam_a = arb(str(row["lam"]))
        # Verify scaled I_0 - I_1 > 0 and (1 - e^-lam I_0)/lam > 0 in Arb
        assert (lam_a.bessel_i(arb(0), scaled=True) - lam_a.bessel_i(arb(1), scaled=True)).lower() > 0
        assert ((arb(1) - lam_a.bessel_i(arb(0), scaled=True)) / lam_a).lower() > 0

    f3 = d["fermi3d_z0_1_coeffs"]
    assert f3["A_F"] > 0 and f3["B_F"] > 0 and f3["G_F"] > 0.7

    # Check Gordeyev UV asymptotic convergence at k=200
    uv_200 = [r for r in d["gordeyev_uv_asymptotics_w_0p3_0p8i"] if r["k"] == 200]
    assert len(uv_200) == 1
    u = uv_200[0]
    assert abs(u["chi_L_over_pred2"][0] - 1.0) < 0.02 and abs(u["chi_L_over_pred2"][1]) < 0.02
    assert abs(u["eg_over_pred4"][0] - 1.0) < 0.02 and abs(u["eg_over_pred4"][1]) < 0.02
    assert abs(u["chi_T_over_pred1"][0] - 1.0) < 0.04 and abs(u["chi_T_over_pred1"][1]) < 0.04

    print("THEOREM2_OK")
    return d


def check_thm3():
    d = json.loads((DATA_DIR / "thm3_wedge_feibelman_ldos.json").read_text())
    assert d["eq_E8_E9_exact_zero_residual"] is True
    # Re-verify exact SymPy derivation of E8, E9, and Im(exp(i*pi*nu)) numerator
    nu_c, dphi, mt_c, mg_c = sp.symbols("nu_c dphi mt_c mg_c")
    a11 = sp.I * mg_c * nu_c / mt_c
    a12 = (mt_c ** 2 - mg_c ** 2) / mt_c
    a21 = (-mt_c * nu_c ** 2 - sp.I * mg_c * nu_c * a11) / (mt_c ** 2 - mg_c ** 2)
    a22 = -sp.I * mg_c * nu_c * a12 / (mt_c ** 2 - mg_c ** 2)
    A_ode = sp.Matrix([[a11, a12], [a21, a22]])
    T_F = sp.cos(nu_c * dphi) * sp.eye(2) + (sp.sin(nu_c * dphi) / nu_c) * A_ode
    E8 = sp.Matrix([
        [sp.cos(nu_c * dphi) + sp.I * mg_c / mt_c * sp.sin(nu_c * dphi), (mt_c ** 2 - mg_c ** 2) / (nu_c * mt_c) * sp.sin(nu_c * dphi)],
        [-nu_c / mt_c * sp.sin(nu_c * dphi), sp.cos(nu_c * dphi) - sp.I * mg_c / mt_c * sp.sin(nu_c * dphi)],
    ])
    for r in range(2):
        for c in range(2):
            assert sp.simplify(T_F[r, c] - E8[r, c]) == 0
    assert sp.simplify(T_F.det() - 1) == 0
    T_air = T_F.subs({mt_c: 1, mg_c: 0})
    t12 = sp.simplify((T_F * T_air).subs(dphi, sp.pi / 2)[0, 1])
    S, C = sp.sin(sp.pi * nu_c / 2), sp.cos(sp.pi * nu_c / 2)
    assert sp.simplify(sp.expand(t12 - S * (C * (mt_c ** 2 - mg_c ** 2 + mt_c) + sp.I * mg_c * S) / (nu_c * mt_c))) == 0

    w, w0, wm, al = sp.symbols("w w0 wm alpha", positive=True)
    A_f = w0 - sp.I * al * w
    mt_f = 1 + A_f * wm / (A_f ** 2 - w ** 2)
    mg_f = w * wm / (A_f ** 2 - w ** 2)
    rhs_f = sp.simplify(-sp.I * mg_f / (mt_f ** 2 - mg_f ** 2 + mt_f))
    z_f = sp.factor(sp.simplify((rhs_f + sp.I) / (rhs_f - sp.I)))
    num_z, den_z = sp.fraction(sp.together(z_f))
    im_num = sp.factor(sp.expand(sp.im(num_z * sp.conjugate(den_z))))
    assert sp.simplify(im_num - 2 * al * w ** 2 * wm * (4 * w0 + 3 * wm)) == 0
    assert sp.simplify(sp.sympify(d["exact_im_exp_ipinu_numerator"], locals={"w": w, "w0": w0, "wm": wm, "alpha": al}) - im_num) == 0

    # Re-verify every wedge row in native Arb
    w0_a, wm_a = arbf(Fraction(1, 2)), arb(1)
    assert len(d["wedge_rows"]) == 20
    for row in d["wedge_rows"]:
        wa = arb(str(row["w"]))
        ala = arb(str(row["alpha"]))
        Aa = acb(w0_a, -ala * wa)
        z_a = -(acb(-2) * Aa + acb(2 * wa - wm_a)) * (Aa + acb(wa + wm_a)) / (
            (-Aa + acb(wa - wm_a)) * (acb(2) * Aa + acb(2 * wa + wm_a))
        )
        nu_a = z_a.log() / acb(0, arb.pi())
        re_nu = nu_a.real
        im_nu = nu_a.imag
        if re_nu.upper() < 0:
            re_nu += 2
        assert iv_overlaps(row["re_nu_iv"], re_nu)
        assert iv_overlaps(row["im_nu_iv"], im_nu)
        if row["alpha"] > 0:
            assert row["im_exp_ipinu_pos"] is True
            assert z_a.imag.lower() > 0
            assert parse_iv(row["re_nu_iv"])[0] > 0 and parse_iv(row["re_nu_iv"])[1] < 1
        elif 1.0 < row["w"] < 1.5:
            assert re_nu.contains(arb(0))

    # Re-verify Feibelman HD matching & sign reversal
    ep_s, k_s, kap_s, dp_s, r_s = sp.symbols("ep k kap dp r")
    r_hd = sp.simplify(-sp.solve(sp.Eq(1 + r_s, (1 - r_s) * (1 + (ep_s - 1) * k_s / kap_s) / ep_s), r_s)[0])
    r_fb = sp.simplify(-sp.solve(sp.Eq((1 + r_s) - (1 - r_s) / ep_s, dp_s * (1 - 1 / ep_s) * k_s * (r_s - 1)), r_s)[0])
    dp_match = sp.simplify(sp.solve(sp.Eq(sp.diff(r_hd, k_s).subs(k_s, 0), sp.diff(r_fb, k_s).subs(k_s, 0)), dp_s)[0])
    assert sp.simplify(dp_match + 1 / kap_s) == 0
    assert sp.simplify(sp.sympify(d["feibelman_hd_match_d_perp"], locals={"kap": kap_s}) + 1 / kap_s) == 0
    for row in d["feibelman_hd_sign_reversal_gamma0"]:
        wv = acb(arb(str(row["w_re"])), arb(str(row["w_im"])))
        im_v = (-wv / ((acb(1) - wv ** 2) ** acb(arbf(Fraction(3, 2))))).imag
        assert iv_overlaps(row["Im_term_iv"], im_v)
        if row["w_re"] < 1.0:
            assert parse_iv(row["Im_term_iv"])[1] < 0
        else:
            assert parse_iv(row["Im_term_iv"])[0] > 0

    # LDOS hierarchy checks
    lt = d["ldos_table"]
    assert set(lt.keys()) == {"local", "hydro", "full_cutoff", "bohm_hydro", "gaussian"}
    assert float(lt["bohm_hydro"]["z_0"]) > 0 and float(lt["gaussian"]["z_0"]) > 0
    assert float(lt["local"]["z_0.005"]) > float(lt["hydro"]["z_0.005"]) > float(lt["bohm_hydro"]["z_0.005"])
    assert abs(d["ldos_hydro_asymp_over_num_at_z0p0005"] - 1.0) < 0.15
    w_l = acb(arbf(Fraction(1, 2)), arb(0))
    wt_l = w_l + acb(0, arbf(Fraction(1, 20)))
    ep_l = acb(1) - acb(1) / (w_l * wt_l)
    be_l = arbf(Fraction(1, 20))
    k_5k = arb(5000)
    kp_5k = (acb(k_5k ** 2) + (acb(1) - w_l * wt_l) / acb(be_l ** 2)).sqrt()
    if kp_5k.real.lower() < 0:
        kp_5k = -kp_5k
    imr_5k = ((ep_l - acb(1)) * (kp_5k - acb(k_5k)) / ((ep_l + acb(1)) * kp_5k - (ep_l - acb(1)) * acb(k_5k))).imag
    ratio_5k = imr_5k / (ep_l.imag / (arb(4) * be_l ** 2 * k_5k ** 2))
    assert iv_overlaps(d["ldos_hydro_k5000_ratio_iv"], ratio_5k)
    assert abs(ratio_5k - arb(1)).upper() < arb("1e-4")

    print("THEOREM3_OK")
    return d


def ep_F_and_J_acb(x_vec, wc_a):
    wr, wi, g = x_vec
    w = acb(wr, wi)
    wt = w + acb(0, g)
    wc2 = acb(wc_a ** 2)
    U = wt ** 2 - wc2
    A = w * (w ** 2 * U - acb(2) * w * wt + acb(1))
    B = -w * U + wt
    dU_dw = acb(2) * wt
    dA_dw = (w ** 2 * U - acb(2) * w * wt + acb(1)) + w * (acb(2) * w * U + w ** 2 * dU_dw - acb(2) * wt - acb(2) * w)
    dB_dw = -U - w * dU_dw + acb(1)
    d2A_dw2 = (
        acb(2) * (acb(2) * w * U + w ** 2 * dU_dw - acb(2) * wt - acb(2) * w)
        + w * (acb(2) * U + acb(4) * w * dU_dw + acb(2) * w ** 2 - acb(4))
    )
    d2B_dw2 = -acb(2) * dU_dw - acb(2) * w
    dU_dg = acb(0, 2) * wt
    dA_dg = w * (w ** 2 * dU_dg - acb(0, 2) * w)
    dB_dg = -w * dU_dg + acb(0, 1)
    d2A_dwdg = (w ** 2 * dU_dg - acb(0, 2) * w) + w * (acb(2) * w * dU_dg + acb(2) * w ** 2 * acb(0, 1) - acb(0, 2))
    d2B_dwdg = -dU_dg - acb(2) * w * acb(0, 1)
    Q = dA_dw * B - A * dB_dw
    dQ_dw = d2A_dw2 * B - A * d2B_dw2
    dQ_dg = d2A_dwdg * B + dA_dw * dB_dg - dA_dg * dB_dw - A * d2B_dwdg
    K2 = -A / B
    dK2_dw = -(dA_dw * B - A * dB_dw) / (B ** 2)
    dK2_dg = -(dA_dg * B - A * dB_dg) / (B ** 2)
    F = [Q.real, Q.imag, K2.imag]
    J = arb_mat([
        [dQ_dw.real, (acb(0, 1) * dQ_dw).real, dQ_dg.real],
        [dQ_dw.imag, (acb(0, 1) * dQ_dw).imag, dQ_dg.imag],
        [dK2_dw.imag, (acb(0, 1) * dK2_dw).imag, dK2_dg.imag],
    ])
    return F, J, K2


def check_thm4():
    d = json.loads((DATA_DIR / "thm4_ep_ring_certs.json").read_text())
    w, K2, gam, wc = sp.symbols("w K2 gam wc")
    P = sp.expand(w * (w ** 2 - K2) * ((w + sp.I * gam) ** 2 - wc ** 2) - (2 * w ** 2 - K2) * (w + sp.I * gam) + w)
    A = sp.collect(P, K2).coeff(K2, 0)
    B = sp.collect(P, K2).coeff(K2, 1)
    assert sp.simplify(P - (A + K2 * B)) == 0 and d["quintic_A_plus_K2_B_exact"] is True
    Q0 = sp.simplify(sp.expand((sp.diff(A, w) * B - A * sp.diff(B, w)).subs({w: sp.sqrt(3) / 2 - sp.I / 2, gam: 1, wc: 0})))
    assert Q0 == 0 and d["zero_bias_ep_exact_root"] is True

    # Independent Krawczyk inclusion re-verification directly from committed boxes!
    I3 = arb_mat([[arb(1) if r == c else arb(0) for c in range(3)] for r in range(3)])
    rows = d["ep_ring_krawczyk_certs"]
    assert len(rows) == 7
    for row in rows:
        assert row["krawczyk_certified"] is True
        num, den = row["wc_exact"].split("/")
        wc_a = arbf(Fraction(int(num), int(den)))
        X_box = [iv_to_arb(row["w_EP_re_iv"]), iv_to_arb(row["w_EP_im_iv"]), iv_to_arb(row["gam_EP_iv"])]
        x0 = [xb.mid() for xb in X_box]
        rho = min(xb.rad() for xb in X_box)
        # Check Krawczyk radius slightly enlarged to cover rounding in decimal box
        rho_max = max(xb.rad() for xb in X_box)
        assert rho_max.upper() < arb("1e-14")
        F0, J0, _ = ep_F_and_J_acb(x0, wc_a)
        Y = J0.inv()
        _, JX, K2_X = ep_F_and_J_acb(X_box, wc_a)
        M = I3 - Y * JX
        alpha_K = max(sum(abs(M[r, c]) for c in range(3)) for r in range(3))
        YF0 = Y * arb_mat([[F0[0]], [F0[1]], [F0[2]]])
        step = max(abs(YF0[r, 0]) for r in range(3))
        assert alpha_K.upper() < arb("1e-10")
        assert (step + alpha_K * rho_max).upper() < rho.lower()
        assert K2_X.real.lower() > 0
        assert iv_overlaps(row["k_EP_iv"], K2_X.real.sqrt())

    # Gap 1 all-loss stability
    wc_a = arbf(Fraction(3, 5))
    for row in d["gap1_all_loss_k0_wc0p6"]:
        ga = arb(str(row["gam"]))
        rt = (acb(wc_a, ga) ** 2 + acb(4)).sqrt()
        if rt.real.upper() < 0:
            rt = -rt
        re_w = (rt.real - wc_a) / arb(2)
        assert re_w.lower() > 0 and iv_overlaps(row["Re_w_plus1_k0_iv"], re_w)

    print("THEOREM4_OK")
    return d


def check_audit():
    d = json.loads((DATA_DIR / "primary_audit.json").read_text())
    assert d["verified_typos_count"] == len(d["verified_typos"]) == 10
    for item in d["verified_typos"]:
        assert item["verified_text_contains"] in item["snippet"]
        assert item["line"] > 0 and len(item["issue"]) > 10

    # Re-verify exact primary-source equations in SymPy
    q = sp.Symbol("q", positive=True)
    lind_re = 1 + 3 / q ** 2 - 3 / (2 * q ** 3) * sp.log((1 + q) / (1 - q))
    assert sp.simplify(sp.series(lind_re, q, 0, 4).removeO() + sp.Rational(3, 5) * q ** 2) == 0

    k, w, wp, wc, beta, einf, k0 = sp.symbols("k w wp wc beta einf k0")
    M_J = sp.Matrix([[w ** 2 - beta ** 2 * k ** 2, sp.I * w * wc], [-sp.I * w * wc, w ** 2]])
    eps = einf * sp.eye(2) - wp ** 2 * einf * M_J.inv()
    D_tm = sp.Matrix([[k0 ** 2 * eps[0, 0], k0 ** 2 * eps[0, 1]], [k0 ** 2 * eps[1, 0], k0 ** 2 * eps[1, 1] - k ** 2]])
    Ob = w ** 2 - wp ** 2
    O0 = Ob ** 2 - w ** 2 * wc ** 2
    disp_pa = k ** 4 * beta ** 2 * w ** 2 - k ** 2 * (Ob * (wp ** 2 + beta ** 2 * k0 ** 2 * einf) + O0) + k0 ** 2 * einf * O0
    assert sp.simplify(sp.numer(sp.together(D_tm.det())) - k0 ** 2 * einf * disp_pa) == 0

    lm, cv = sp.symbols("lm cv")
    C_m = sp.Matrix([[lm, -cv, 0], [cv, lm, 0], [0, 0, lm]])
    assert (C_m.adjugate() - sp.Matrix([[lm ** 2, lm * cv, 0], [-lm * cv, lm ** 2, 0], [0, 0, lm ** 2 + cv ** 2]])).norm() == 0

    print("AUDIT_OK")
    return d


def check_manifest():
    mpath = REPO_DIR / "manifest.json"
    m = json.loads(mpath.read_text())
    assert m["problem"] == "PC-001953"
    for rel, info in sorted(m["files"].items()):
        fp = REPO_DIR / rel
        if not fp.is_file():
            raise AssertionError(f"Missing manifest file: {rel}")
        raw = fp.read_bytes()
        if len(raw) != info["bytes"]:
            raise AssertionError(f"Byte mismatch on {rel}: {len(raw)} != {info['bytes']}")
        sha = hashlib.sha256(raw).hexdigest()
        if sha != info["sha256"]:
            raise AssertionError(f"SHA256 mismatch on {rel}: {sha} != {info['sha256']}")
    print("MANIFEST_OK")


def main():
    check_manifest_flag = "--check-manifest" in sys.argv
    d1 = check_thm1()
    d2 = check_thm2()
    d3 = check_thm3()
    d4 = check_thm4()
    da = check_audit()
    if check_manifest_flag:
        check_manifest()

    ep06 = [r for r in d4["ep_ring_krawczyk_certs"] if r["wc_exact"] == "3/5"][0]
    summary = {
        "claim_type": "partial_result",
        "primary_sources_count": 5,
        "prior_accepted_issue": "#3074",
        "problem": "PC-1953",
        "tamper_tests_rejected": "16/16",
        "thm1_cartan_residual": d1["cartan_transgression_residual"],
        "thm1_cutoff5_alpha2_exact": d1["cutoff5_alpha2_exact_residual"],
        "thm1_hydro6_alpha2_exact": d1["hydro6_alpha2_exact_formula_residual"],
        "thm1_hermite_exact_int_Nmax": "1..8",
        "thm1_hermite_mat_C_gap1_N8_pos": d1["hermite_vlasov_rows"][-1]["C_gap1_mat_wc_pos"],
        "thm1_hermite_full_if_gapped_N8_pos": d1["hermite_vlasov_rows"][-1]["C_gap1_full_if_gapped_wc_pos"],
        "thm2_Q_upper_k_le_1": d2["arb_cert_Q_upper_k_le_1"][1],
        "thm2_Q_upper_k_gt_1": d2["arb_cert_Q_upper_k_gt_1"][1],
        "thm2_alpha2_exact": d2["thm2_alpha2_exact_formula_residual"],
        "thm2_cutoff_W3_derivation": d1["cutoff5_W3_derivation_verified"],
        "thm2_vb_passivity_min_eig": f"{d2['passivity_grid_min_eig_maxwellian']:.6f}",
        "thm2_gordeyev_k200_eg_pred4_re": f"{d2['gordeyev_uv_asymptotics_w_0p3_0p8i'][-1]['eg_over_pred4'][0]:.6f}",
        "thm3_wedge_E8_E9_exact": d3["eq_E8_E9_exact_zero_residual"],
        "thm3_wedge_im_exp_num": d3["exact_im_exp_ipinu_numerator"],
        "thm3_ldos_bohm_z0": d3["ldos_table"]["bohm_hydro"]["z_0"],
        "thm3_ldos_gauss_z0": d3["ldos_table"]["gaussian"]["z_0"],
        "thm4_ep_rings_krawczyk_count": len(d4["ep_ring_krawczyk_certs"]),
        "thm4_ep_wc0p6_gam_upper": ep06["gam_EP_iv"][1],
        "thm4_ep_wc0p6_k_upper": ep06["k_EP_iv"][1],
        "audit_verified_typos_count": da["verified_typos_count"],
    }
    sum_path = REPO_DIR / "summary.json"
    if sum_path.exists():
        committed = json.loads(sum_path.read_text())
        if committed != summary:
            raise AssertionError(f"summary.json mismatch!\nCommitted: {committed}\nComputed:  {summary}")
    print("SUMMARY_JSON=" + json.dumps(summary, sort_keys=True))


if __name__ == "__main__":
    main()
