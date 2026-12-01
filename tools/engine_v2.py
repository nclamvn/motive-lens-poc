"""Bàn đọc động cơ, engine v2 (spec/ENGINE_v2.md).

python3 tools/engine_v2.py predict              dự báo v2 trên dữ liệu hiện tại, ghi build/predictions_v2.json
python3 tools/engine_v2.py bundle FILE          dự báo v2 trên một gói đóng băng đã lưu
python3 tools/engine_v2.py check                kiểm bản v1 vector hóa khớp engine v1 gốc

Lõi dùng chung cho dữ liệu thật và bộ kiểm giả lập: hàm v2_core, v1_core, literal_core
làm việc trên mảng numpy, không phụ thuộc định dạng sổ.
"""
import json, math, os, sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
WORLDS = ["W0", "W1", "W2", "W3", "W4"]
Q = {"P": 1.0, "S": 0.75, "H": 0.5, "X": 0.25}
UNCAPTURED = 0.8
V2 = {"version": "2.1", "eps": 0.1, "k_candor": 6, "lambda_g_mean": 0.85, "lambda_g_k": 20, "rho": 0.8,
      "samples": 4000, "seed": 20261201, "g6_draws": 200, "g6_conc": 5, "g6_flag": 0.30, "g5_cluster": 3}
V1 = {"lambda_mean": 0.35, "k": 10, "samples": 4000}


# ---------- Lõi dạng mảng ----------
# T: (E,5) likelihood do người gán nhãn cho; q: (E,); actor_idx: (E,) chỉ số tác nhân;
# is_act: (E,) bool; cand_mean: (A,); prior: (5,); d: (E,) trọng số cụm.

def _beta(rng, m, k, size):
    a = np.maximum(m * k, 0.05); b = np.maximum((1 - m) * k, 0.05)
    return rng.beta(a, b, size=size)


def _loglik(T, q, c_ev):
    """T (E,5), q (E,), c_ev (S,E) -> log L (S,E,5)."""
    tb = T.mean(axis=1)                                   # (E,)
    inner = c_ev[:, :, None] * T[None] + (1 - c_ev)[:, :, None] * tb[None, :, None]
    return np.log((1 - q)[None, :, None] + q[None, :, None] * inner)


def v1_core(T, q, actor_idx, is_act, cand_mean, prior, rng, S=V1["samples"]):
    """v1: trung bình posterior từng mẫu, λ toàn cục, prior điểm."""
    A = len(cand_mean)
    c = _beta(rng, cand_mean[None, :], V1["k"], (S, A))
    lam = _beta(rng, V1["lambda_mean"], V1["k"], (S,))
    c_ev = np.where(is_act[None, :], 1.0, c[:, actor_idx])
    ll = _loglik(T, q, c_ev).sum(axis=1) * lam[:, None]    # (S,5)
    lp = np.log(prior)[None] + ll
    lp -= lp.max(axis=1, keepdims=True)
    post = np.exp(lp); post /= post.sum(axis=1, keepdims=True)
    m = post.mean(axis=0)
    return m / m.sum()


def literal_core(T, prior):
    lp = np.log(prior) + np.log(T).sum(axis=0)
    lp -= lp.max(); p = np.exp(lp)
    return p / p.sum()


def cluster_weights(clusters, rho=V2["rho"]):
    from collections import Counter
    n = Counter(clusters)
    return np.array([1.0 / (1 + rho * (n[c] - 1)) for c in clusters])


def v2_core(T, q, actor_idx, is_act, cand_mean, prior, d, rng, P=V2, want_detail=False):
    """v2: biên hóa đúng theo trọng số likelihood, cụm nguồn, prior chống quá tự tin."""
    S = P["samples"]; A = len(cand_mean)
    pri = (1 - P["eps"]) * prior + P["eps"] / 5
    c = _beta(rng, cand_mean[None, :], P["k_candor"], (S, A))
    lam = _beta(rng, P["lambda_g_mean"], P["lambda_g_k"], (S,))
    c_ev = np.where(is_act[None, :], 1.0, c[:, actor_idx])
    ll = (_loglik(T, q, c_ev) * d[None, :, None]).sum(axis=1) * lam[:, None]   # (S,5)
    lj = np.log(pri)[None] + ll                                               # log p(w, s) + const
    mx = lj.max()
    J = np.exp(lj - mx)                                                       # (S,5)
    post = J.sum(axis=0); post /= post.sum()
    if not want_detail:
        return post
    ws = J.sum(axis=1); ws /= ws.sum()                                        # trọng số mẫu
    cond = J / J.sum(axis=1, keepdims=True)                                   # p(w | E, s)
    band = []
    for j in range(5):
        o = np.argsort(cond[:, j]); cw = np.cumsum(ws[o])
        band.append([float(cond[o[np.searchsorted(cw, 0.1)], j]), float(cond[o[min(np.searchsorted(cw, 0.9), S - 1)], j])])
    learned = (ws[:, None] * c).sum(axis=0)
    ess = 1.0 / (ws ** 2).sum()
    return post, band, learned, float(ess), pri


def g6_fragility(T, q, actor_idx, is_act, cand_mean, pri, d, rng, P=V2):
    top = int(np.argmax(v2_core(T, q, actor_idx, is_act, cand_mean, pri, d, np.random.default_rng(P["seed"]), dict(P, eps=0.0))))
    flips = 0
    Pq = dict(P, eps=0.0, samples=800)
    for _ in range(P["g6_draws"]):
        alt = rng.dirichlet(pri * P["g6_conc"] + 1e-3)
        alt = np.clip(alt, 1e-4, None); alt /= alt.sum()
        if int(np.argmax(v2_core(T, q, actor_idx, is_act, cand_mean, alt, d, rng, Pq))) != top:
            flips += 1
    return flips / P["g6_draws"]


# ---------- Nối với sổ ----------
def arrays_from(b, L):
    ev = b["events"]["events"]
    actors = list(L["candor"].keys())
    ai = {a: i for i, a in enumerate(actors)}
    T = np.array([L["events"][e["id"]]["T"] for e in ev], float)
    q = np.array([Q[e["tier"]] * (UNCAPTURED if e.get("capture_status") == "uncaptured" else 1) for e in ev])
    actor_idx = np.array([ai[e["actor"]] for e in ev])
    is_act = np.array([e["kind"] == "act" for e in ev])
    cand = np.array([L["candor"][a]["c"] for a in actors])
    prior = np.array([L["priors"][w] for w in WORLDS], float)
    cmap = declared_clusters()
    clusters = [e.get("cluster") or cmap.get(e["id"]) or e["id"] for e in ev]
    return T, q, actor_idx, is_act, cand, prior, clusters, actors


def declared_clusters():
    import yaml
    f = os.path.join(ROOT, "data", "clusters_v2.yaml")
    if not os.path.exists(f):
        return {}
    return {e: c["id"] for c in yaml.safe_load(open(f, encoding="utf-8"))["clusters"] for e in c["events"]}


def g5_flags(b, clusters):
    from collections import Counter
    out = []
    ev = b["events"]["events"]
    by = Counter((clusters[i], e.get("round", 1)) for i, e in enumerate(ev))
    for (c, r), n in by.items():
        if n >= V2["g5_cluster"]:
            out.append(f"G5 cụm {c} có {n} sự kiện trong vòng {r}: đã gộp theo ρ")
    return out


def predict_v2(b):
    per = {}
    for name, L in b["labels"].items():
        T, q, ai, ia, cand, prior, clusters, actors = arrays_from(b, L)
        d = cluster_weights(clusters)
        post, band, learned, ess, pri = v2_core(T, q, ai, ia, cand, prior, d, np.random.default_rng(V2["seed"]), want_detail=True)
        frag = g6_fragility(T, q, ai, ia, cand, pri, d, np.random.default_rng(V2["seed"] + 1))
        per[name] = {"v2": post.tolist(), "band": band, "prior_used": pri.tolist(),
                     "learned_candor": {a: round(float(x), 3) for a, x in zip(actors, learned)},
                     "elicited_candor": {a: float(c) for a, c in zip(actors, cand)},
                     "ess": round(ess, 1), "g6_flip_rate": frag, "g6_fragile": frag > V2["g6_flag"],
                     "v1_vec": v1_core(T, q, ai, ia, cand, prior, np.random.default_rng(V2["seed"])).tolist(),
                     "literal": literal_core(T, prior).tolist()}
        g5 = g5_flags(b, clusters)
    blind = [n for n, L in b["labels"].items() if L.get("blind")]
    pool = lambda k: [sum(per[n][k][j] for n in blind) / len(blind) for j in range(5)]
    return {"engine": "v2", "params": V2, "worlds": WORLDS, "per_labeler": per, "blind_labelers": blind,
            "ensemble": {"v2": pool("v2"), "v1_vec": pool("v1_vec"), "literal": pool("literal")}, "g5": g5}


# ---------- v2.2: prior động (spec mục 6) ----------
DYN = {"version": "2.2", "window_days": 180, "a": 0.5, "age_months": 120, "eps_min": 0.1, "eps_max": 0.6,
       "kappa": 0.5, "domains": ["crypto", "complexity"], "horizon_end": "2027-01-31"}


def dyn_from_counts(n1, n2, n2_dom, tau_days, labeler_prior, kappa=DYN["kappa"], P=DYN):
    a = P["a"]; half = P["window_days"] / 2
    g = max(0.0, math.log((n2 + a) / (n1 + a)) / half)            # mỗi ngày
    if g > 0:
        t_half_months = (math.log(2) / g) / 30.44
        eps = 1 - 2 ** (-P["age_months"] / t_half_months)
    else:
        t_half_months = float("inf"); eps = 0.0
    eps = min(max(eps, P["eps_min"]), P["eps_max"])
    r = (n2_dom + a) / half * math.exp(g * half / 4)
    gp = min(g / 2, math.log(2) / 30)
    integ = tau_days if gp < 1e-12 else (math.exp(gp * tau_days) - 1) / gp
    lam = kappa * r * integ
    p0 = math.exp(-lam)
    pdyn = np.array([p0] + [(1 - p0) / 4] * 4)
    pi = (1 - eps) * np.asarray(labeler_prior, float) + eps * pdyn
    return pi / pi.sum(), {"g_per_month": g * 30.44, "t_half_months": t_half_months, "eps_dyn": eps,
                           "rate_dom_per_month": r * 30.44, "Lambda": lam, "pi_dyn": pdyn.tolist()}


def dynamic_prior(as_of, labeler_prior, horizon_end=DYN["horizon_end"], domains=DYN["domains"], kappa=DYN["kappa"]):
    """G7: chỉ dùng mục có ngày <= as_of."""
    import yaml, datetime as dt
    rec = yaml.safe_load(open(os.path.join(ROOT, "data", "breakthroughs.yaml"), encoding="utf-8"))["entries"]
    as_s = str(as_of).replace("Z", "")
    as_of_t = dt.datetime.fromisoformat(as_s if "T" in as_s else as_s + "T00:00:00")
    as_of_d = as_of_t.date()
    start = as_of_d - dt.timedelta(days=DYN["window_days"]); mid = as_of_d - dt.timedelta(days=DYN["window_days"] / 2)
    used, n1, n2, n2d = [], 0.0, 0.0, 0.0
    for e in rec:
        d = e["date"] if isinstance(e["date"], dt.date) else dt.date.fromisoformat(str(e["date"]))
        w = 0.0 if e.get("status") == "retracted" else float(e["weight"])
        tm = str(e.get("time_utc", "23:59:59"))
        ts = dt.datetime.fromisoformat(f"{d.isoformat()}T{tm if tm.count(':') == 2 else tm + ':00'}")
        if ts > as_of_t or d <= start:          # G7: so đến từng giây; mục chỉ có ngày coi như cuối ngày
            continue
        used.append(e["id"])
        if d <= mid: n1 += w
        else:
            n2 += w
            if e["domain"] in domains: n2d += w
    tau = (dt.date.fromisoformat(horizon_end) - as_of_d).days
    pi, info = dyn_from_counts(n1, n2, n2d, tau, labeler_prior, kappa)
    info.update({"as_of": str(as_of_d), "used": used, "n1": n1, "n2": n2, "n2_dom": n2d, "tau_days": tau})
    return pi, info


def predict_v22(b, as_of):
    per = {}
    for name, L in b["labels"].items():
        T, q, ai, ia, cand, prior, clusters, actors = arrays_from(b, L)
        d = cluster_weights(clusters)
        pi, info = dynamic_prior(as_of, prior)
        P = dict(V2, eps=0.0)
        post, band, learned, ess, _ = v2_core(T, q, ai, ia, cand, pi, d, np.random.default_rng(V2["seed"]), P, want_detail=True)
        frag = g6_fragility(T, q, ai, ia, cand, pi, d, np.random.default_rng(V2["seed"] + 1))
        per[name] = {"v22": post.tolist(), "band": band, "prior_used": pi.tolist(), "dyn": info,
                     "learned_candor": {a: round(float(x), 3) for a, x in zip(actors, learned)},
                     "g6_flip_rate": frag, "g6_fragile": frag > V2["g6_flag"], "ess": round(ess, 1)}
    blind = [n for n, L in b["labels"].items() if L.get("blind")]
    return {"engine": "v2.2", "params": {**V2, "eps": "dynamic", "dyn": DYN}, "per_labeler": per, "blind_labelers": blind,
            "ensemble": {"v22": [sum(per[n]["v22"][j] for n in blind) / len(blind) for j in range(5)]}}


def load_bundle_file(path):
    core = json.load(open(path, encoding="utf-8"))
    return core


def fmt(v):
    return " ".join(f"{w}={x:.3f}" for w, x in zip(WORLDS, v))


def main():
    import engine as v1
    cmd = sys.argv[1] if len(sys.argv) > 1 else "predict"
    if cmd == "check":
        b = v1.load(); v1.gates(b)
        ref = v1.predict(b)["ensemble"]["motive"]
        out = predict_v2(b)["ensemble"]["v1_vec"]
        diff = max(abs(a - c) for a, c in zip(ref, out))
        print("v1 gốc     :", fmt(ref)); print("v1 vector  :", fmt(out)); print("lệch tối đa:", round(diff, 4))
        print("KHỚP" if diff < 0.02 else "KHÔNG KHỚP"); return
    if cmd == "bundle":
        b = load_bundle_file(sys.argv[2])
    else:
        b = v1.load(); v1.gates(b)
    out = predict_v2(b)
    os.makedirs(os.path.join(ROOT, "build"), exist_ok=True)
    if cmd == "predict":
        json.dump(out, open(os.path.join(ROOT, "build", "predictions_v2.json"), "w"), ensure_ascii=False, indent=1)
    e = out["ensemble"]
    print("v2      :", fmt(e["v2"])); print("v1 (vec):", fmt(e["v1_vec"])); print("nghĩa đen:", fmt(e["literal"]))
    for n, r in out["per_labeler"].items():
        print(f"  {n}: v2 {fmt(r['v2'])} | G6 đảo {r['g6_flip_rate']:.0%}{' MONG MANH' if r['g6_fragile'] else ''} | ESS {r['ess']}")
    for f in out["g5"]: print(" ", f)
    if len(sys.argv) > 3 or cmd == "predict":
        pass
    return out


if __name__ == "__main__":
    main()
