"""Bộ kiểm giả lập cho engine v2 (spec/ENGINE_v2.md mục 4).

python3 tools/simulate_v2.py [số ca mỗi chế độ]   -> sim_v2/report.json, sim_v2/REPORT.md

Mỗi ca có thế giới thật đã biết. Tác nhân có độ thẳng thắn thật (ẩn), người gán nhãn
chỉ có ước lượng. Sự kiện sinh theo quá trình: với xác suất q là tín hiệu thật, trong đó
nguồn thật thà để lộ T(w*), nguồn dối nói bừa (hoặc kéo về một thế giới cố định ở R5);
với xác suất 1-q là nhiễu.
"""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine_v2 import v1_core, v2_core, literal_core, cluster_weights, WORLDS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = np.array([0.45, 0.25, 0.15, 0.10, 0.05])
QV = np.array([1.0, 0.75, 0.5, 0.25]); QP = np.array([0.4, 0.3, 0.2, 0.1])
REGIMES = {
    "R1": "Thật thà, người gán nhãn đánh giá thấp độ thẳng thắn",
    "R2": "Dối trá, người gán nhãn đánh giá gần đúng",
    "R3": "Hỗn hợp, ước lượng có nhiễu",
    "R4": "Đếm trùng trên nền hỗn hợp",
    "R5": "Dối có hướng (ngoài mô hình)",
    "R6": "Prior lệch, thế giới thật rút đều",
}


def make_case(regime, rng, n_target=25):
    A = int(rng.integers(6, 10))
    if regime == "R1":
        c_true = rng.beta(0.9 * 20, 0.1 * 20, A); m = rng.uniform(0.3, 0.6, A)
    elif regime in ("R2", "R5"):
        bad = rng.random(A) < 0.5
        c_true = np.where(bad, rng.beta(0.15 * 15, 0.85 * 15, A), rng.beta(0.8 * 15, 0.2 * 15, A))
        m = np.clip(c_true + rng.normal(0, 0.1, A), 0.02, 0.98)
    else:
        c_true = rng.uniform(0.05, 0.95, A); m = np.clip(c_true + rng.normal(0, 0.2, A), 0.02, 0.98)
    prior = rng.dirichlet(BASE * 30); prior = np.clip(prior, 1e-3, None); prior /= prior.sum()
    w_true = int(rng.integers(0, 5)) if regime == "R6" else int(rng.choice(5, p=prior))
    motive = rng.integers(0, 5, A) if regime == "R5" else None
    rows = []
    tries = 0
    while len(rows) < n_target and tries < 2000:
        tries += 1
        a = int(rng.integers(0, A))
        T_true = 0.05 + 0.9 * rng.beta(0.7, 0.7, 5)
        q = float(rng.choice(QV, p=QP))
        act = rng.random() < 0.25
        c = 1.0 if act else c_true[a]
        if rng.random() < q:
            if rng.random() < c:
                ph = T_true[w_true]
            else:
                ph = T_true[motive[a]] if motive is not None else T_true.mean()
        else:
            ph = T_true.mean()
        if rng.random() < ph:
            T_lab = np.clip(T_true + rng.normal(0, 0.08, 5), 0.02, 0.98)
            rows.append((T_lab, q, a, act, len(rows)))
    if regime == "R4":
        extra = []
        for r in rows:
            if not r[3] and rng.random() < 0.3:
                extra += [r] * int(rng.integers(1, 4))
        rows += extra
    # Khai báo trùng nguồn: người lập sổ bắt được mỗi bản sao với xác suất 0,7
    seen = set(); groups = []
    for r in rows:
        gid = r[4]
        if gid in seen and rng.random() > 0.7:
            groups.append(f"miss{len(groups)}")
        else:
            groups.append(f"g{gid}")
        seen.add(gid)
    T = np.array([r[0] for r in rows]); q = np.array([r[1] for r in rows])
    ai = np.array([r[2] for r in rows]); ia = np.array([r[3] for r in rows])
    return T, q, ai, ia, m, prior, w_true, groups


def brier(p, w):
    y = np.zeros(5); y[w] = 1
    return float(((np.asarray(p) - y) ** 2).sum())


def run(n_per=300, seed=4242):
    rng = np.random.default_rng(seed)
    res = {}
    for R in REGIMES:
        rows = []
        for i in range(n_per):
            T, q, ai, ia, m, prior, w, groups = make_case(R, rng)
            d = cluster_weights(groups)
            r1 = np.random.default_rng(seed + i)
            p1 = v1_core(T, q, ai, ia, m, prior, r1)
            p2 = v2_core(T, q, ai, ia, m, prior, d, np.random.default_rng(seed + i))
            pl = literal_core(T, prior)
            rows.append([brier(p1, w), brier(p2, w), brier(pl, w), brier(prior, w),
                         int(np.argmax(p1) == w), int(np.argmax(p2) == w), int(np.argmax(pl) == w)])
        a = np.array(rows)
        diff = a[:, 1] - a[:, 0]
        bs = [rng.choice(diff, len(diff)).mean() for _ in range(1000)]
        res[R] = {"desc": REGIMES[R], "n": n_per,
                  "brier": {"v1": a[:, 0].mean(), "v2": a[:, 1].mean(), "literal": a[:, 2].mean(), "prior": a[:, 3].mean()},
                  "top1": {"v1": a[:, 4].mean(), "v2": a[:, 5].mean(), "literal": a[:, 6].mean()},
                  "v2_minus_v1": {"mean": diff.mean(), "ci90": [float(np.quantile(bs, 0.05)), float(np.quantile(bs, 0.95))]}}
        print(R, {k: round(v, 3) for k, v in res[R]["brier"].items()}, "v2-v1", round(diff.mean(), 3))
    return res


def accept(res):
    """Tiêu chí đề xuất ở spec mục 4."""
    c1 = all(res[R]["brier"]["v2"] <= res[R]["brier"]["v1"] + 0.02 for R in res)
    c2 = all(res[R]["brier"]["v2"] < res[R]["brier"]["v1"] for R in ("R1", "R6"))
    c3 = {R: res[R]["brier"]["v2"] < res[R]["brier"]["literal"] for R in ("R2", "R4", "R5")}
    c1, c2 = bool(c1), bool(c2); c3 = {k: bool(v) for k, v in c3.items()}
    return {"khong_te_hon_v1_qua_0.02_o_moi_che_do": c1, "tot_hon_v1_o_R1_R6": c2, "tot_hon_nghia_den": c3,
            "dat": c1 and c2 and all(c3.values())}


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    res = run(n)
    acc = accept(res)
    os.makedirs(os.path.join(ROOT, "sim_v2"), exist_ok=True)
    json.dump({"results": res, "acceptance": acc}, open(os.path.join(ROOT, "sim_v2", "report.json"), "w"), ensure_ascii=False, indent=1, default=lambda o: bool(o) if isinstance(o, np.bool_) else float(o))
    print(json.dumps(acc, ensure_ascii=False))
