"""Bộ kiểm cho v2.2 (spec mục 6.4). So v2.1 và v2.2 trên R1–R6, R7 (tăng tốc), R7s (đối chứng tĩnh).

python3 tools/simulate_v22.py [số ca mỗi chế độ]   -> sim_v2/report_v22.json
"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine_v2 import v2_core, literal_core, cluster_weights, dyn_from_counts, V2
from simulate_v2 import make_case, brier, REGIMES, BASE, QV, QP

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KAPPA = 0.5
R_STAT = 0.021           # đột phá/ngày trong lĩnh vực, khớp W0 của tần suất nền cũ
GROWTH = math.log(10) / 365   # R7: tốc độ tăng 10 lần trong một năm


def record(rng, rate_fn, as_of):
    """Đếm Poisson trong hai nửa 90 ngày trước as_of; mọi lĩnh vực = 2 x lĩnh vực của ca."""
    def integ(a, b, n=30):
        xs = np.linspace(a, b, n); return float(np.trapezoid([rate_fn(x) for x in xs], xs))
    n1 = rng.poisson(2 * integ(as_of - 180, as_of - 90)); n2 = rng.poisson(2 * integ(as_of - 90, as_of))
    n2d = rng.binomial(n2, 0.5)
    return float(n1), float(n2), float(n2d)


def case_dyn(regime, rng):
    """R7 / R7s: thế giới thật đổi theo thời gian, prior người gán nhãn đứng yên."""
    t = float(rng.uniform(0, 365)) + 180
    g = GROWTH if regime == "R7" else 0.0
    rate = lambda x: R_STAT * math.exp(g * (x - 180))
    tau = float(rng.uniform(30, 120))
    xs = np.linspace(t, t + tau, 30); lam = KAPPA * float(np.trapezoid([rate(x) for x in xs], xs))
    s = (t - 180) / 365 if regime == "R7" else 0.0
    cond_base = BASE[1:] / BASE[1:].sum()
    cond = (1 - s) * cond_base + s * np.full(4, 0.25)
    p_true = np.concatenate([[math.exp(-lam)], (1 - math.exp(-lam)) * cond])
    w = int(rng.choice(5, p=p_true))
    T, q, ai, ia, m, prior, _, groups = make_case("R3", rng)
    # thay thế giới thật: sinh lại sự kiện theo w bằng cách gọi make_case với prior ép về w
    T, q, ai, ia, m, _, _, groups = forced_case(rng, w)
    n1, n2, n2d = record(rng, rate, t)
    return T, q, ai, ia, m, prior, w, groups, (n1, n2, n2d, tau)


def forced_case(rng, w_true, n_target=25):
    """Như make_case R3 nhưng thế giới thật cho trước."""
    A = int(rng.integers(6, 10))
    c_true = rng.uniform(0.05, 0.95, A); m = np.clip(c_true + rng.normal(0, 0.2, A), 0.02, 0.98)
    rows = []; tries = 0
    while len(rows) < n_target and tries < 2000:
        tries += 1
        a = int(rng.integers(0, A)); T_true = 0.05 + 0.9 * rng.beta(0.7, 0.7, 5)
        q = float(rng.choice(QV, p=QP)); act = rng.random() < 0.25; c = 1.0 if act else c_true[a]
        ph = (T_true[w_true] if rng.random() < c else T_true.mean()) if rng.random() < q else T_true.mean()
        if rng.random() < ph:
            rows.append((np.clip(T_true + rng.normal(0, 0.08, 5), 0.02, 0.98), q, a, act, len(rows)))
    T = np.array([r[0] for r in rows]); q = np.array([r[1] for r in rows])
    ai = np.array([r[2] for r in rows]); ia = np.array([r[3] for r in rows])
    return T, q, ai, ia, m, None, w_true, [f"g{r[4]}" for r in rows]


def static_record(rng, prior):
    """R1–R6: hồ sơ đứng yên, khớp W0 của prior người gán nhãn."""
    tau = 62.0
    r = -math.log(max(prior[0], 1e-3)) / (KAPPA * tau)
    n1 = rng.poisson(2 * r * 90); n2 = rng.poisson(2 * r * 90); n2d = rng.binomial(n2, 0.5)
    return float(n1), float(n2), float(n2d), tau


def run(n_per=300, seed=5151):
    rng = np.random.default_rng(seed)
    res = {}
    regs = list(REGIMES) + ["R7", "R7s"]
    for R in regs:
        rows = []
        for i in range(n_per):
            if R in ("R7", "R7s"):
                T, q, ai, ia, m, prior, w, groups, (n1, n2, n2d, tau) = case_dyn(R, rng)
            else:
                T, q, ai, ia, m, prior, w, groups = make_case(R, rng)
                n1, n2, n2d, tau = static_record(rng, prior)
            d = cluster_weights(groups)
            p21 = v2_core(T, q, ai, ia, m, prior, d, np.random.default_rng(seed + i))
            pi, _ = dyn_from_counts(n1, n2, n2d, tau, prior, KAPPA)
            p22 = v2_core(T, q, ai, ia, m, pi, d, np.random.default_rng(seed + i), dict(V2, eps=0.0))
            pl = literal_core(T, prior)
            rows.append([brier(p21, w), brier(p22, w), brier(pl, w), brier(prior, w)])
        a = np.array(rows); diff = a[:, 1] - a[:, 0]
        bs = [rng.choice(diff, len(diff)).mean() for _ in range(1000)]
        res[R] = {"n": n_per, "brier": {"v2.1": a[:, 0].mean(), "v2.2": a[:, 1].mean(), "literal": a[:, 2].mean(), "prior": a[:, 3].mean()},
                  "v22_minus_v21": {"mean": float(diff.mean()), "ci90": [float(np.quantile(bs, 0.05)), float(np.quantile(bs, 0.95))]}}
        b = res[R]["brier"]
        print(R, f"v2.1 {b['v2.1']:.3f}  v2.2 {b['v2.2']:.3f}  nghĩa đen {b['literal']:.3f}  prior {b['prior']:.3f}  Δ {diff.mean():+.3f} {[round(x,3) for x in res[R]['v22_minus_v21']['ci90']]}")
    ok_static = all(res[R]["brier"]["v2.2"] <= res[R]["brier"]["v2.1"] + 0.02 for R in list(REGIMES) + ["R7s"])
    ok_dyn = res["R7"]["brier"]["v2.2"] < res["R7"]["brier"]["v2.1"]
    acc = {"khong_te_hon_v21_qua_0.02_o_R1-R6_R7s": bool(ok_static), "tot_hon_v21_o_R7": bool(ok_dyn), "dat": bool(ok_static and ok_dyn)}
    return res, acc


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    res, acc = run(n)
    json.dump({"results": res, "acceptance": acc}, open(os.path.join(ROOT, "sim_v2", "report_v22.json"), "w"), ensure_ascii=False, indent=1, default=float)
    print(json.dumps(acc, ensure_ascii=False))
