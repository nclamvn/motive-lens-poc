"""Bàn đọc động cơ. Engine, cổng kiểm, đóng băng và chấm điểm.

python3 tools/engine.py gates            chạy G1 đến G4
python3 tools/engine.py predict          tính dự báo cho mọi bộ nhãn, ghi build/
python3 tools/engine.py freeze           đóng băng dự báo vào freeze/, kèm hash
python3 tools/engine.py score W2         chấm điểm bản đóng băng khi biết thế giới thật
"""
import hashlib, json, math, os, sys, glob, datetime
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORLDS = ["W0", "W1", "W2", "W3", "W4"]
Q = {"P": 1.0, "S": 0.75, "H": 0.5, "X": 0.25}
UNCAPTURED = 0.8
PARAMS = {"lambda_mean": 0.35, "concentration": 10, "samples": 4000, "seed": 20261130}


class GateError(Exception):
    pass


def p(*a):
    return os.path.join(ROOT, *a)


def load(base=ROOT):
    y = lambda f: yaml.safe_load(open(os.path.join(base, f), encoding="utf-8"))
    labels = {}
    for f in sorted(glob.glob(os.path.join(base, "labels", "*.json"))):
        if f.endswith("TEMPLATE.json"):
            continue
        labels[os.path.basename(f)[:-5]] = json.load(open(f, encoding="utf-8"))
    return {"worlds": y("spec/worlds.yaml"), "actors": y("data/actors.yaml"), "events": y("data/events.yaml"),
            "manifest": y("capture/manifest.yaml"), "labels": labels}


# ---------- Cổng ----------
def gates(b, base=ROOT):
    errs = []
    actors = {a["id"] for a in b["actors"]["actors"]}
    caps = {c["id"]: c for c in b["manifest"]["captures"]}
    ids = [e["id"] for e in b["events"]["events"]]
    if len(ids) != len(set(ids)):
        errs.append("G1 id sự kiện bị trùng")
    for e in b["events"]["events"]:
        tag = e.get("id", "?")
        if e.get("actor") not in actors: errs.append(f"G1 {tag} tác nhân lạ: {e.get('actor')}")
        if e.get("kind") not in ("say", "act"): errs.append(f"G1 {tag} loại sai: {e.get('kind')}")
        if e.get("tier") not in Q: errs.append(f"G1 {tag} tầng sai: {e.get('tier')}")
        if not e.get("url"): errs.append(f"G1 {tag} thiếu url")
        if not e.get("tier_reason"): errs.append(f"G1 {tag} thiếu lý do xếp tầng")
        if e.get("tier") == "P" and not [c for c in e.get("capture", []) if caps.get(c, {}).get("status") == "ok"]:
            errs.append(f"G2 {tag} tầng P nhưng không có bản chụp raw dùng được")
        for c in e.get("capture", []):
            if c not in caps: errs.append(f"G3 {tag} tham chiếu bản chụp không có: {c}")
    rawdir = os.path.join(base, "capture", "raw")
    if not os.path.isdir(rawdir):
        print("G3 cảnh báo: không có capture/raw (bản công khai). Bỏ qua kiểm SHA-256 của bản chụp.")
    for c in (b["manifest"]["captures"] if os.path.isdir(rawdir) else []):
        for f in c["files"]:
            fp = os.path.join(base, "capture", "raw", f["name"])
            if not os.path.exists(fp):
                errs.append(f"G3 thiếu file chụp {f['name']}")
            elif hashlib.sha256(open(fp, "rb").read()).hexdigest() != f["sha256"]:
                errs.append(f"G3 drift: {f['name']} không khớp SHA-256")
    for name, L in b["labels"].items():
        pr = L.get("priors", {})
        if abs(sum(pr.get(w, 0) for w in WORLDS) - 1) > 0.01: errs.append(f"G4 {name} prior không tổng bằng 1")
        for a in actors:
            c = L.get("candor", {}).get(a, {}).get("c")
            if c is None or not 0.02 <= c <= 0.98: errs.append(f"G4 {name} độ thẳng thắn của {a} thiếu hoặc ngoài khoảng")
        for i in ids:
            ev = L.get("events", {}).get(i)
            if not ev: errs.append(f"G4 {name} thiếu nhãn {i}"); continue
            T = ev.get("T", [])
            if len(T) != 5 or any(not 0.01 <= t <= 0.99 for t in T): errs.append(f"G4 {name} {i} T sai dạng hoặc ngoài khoảng")
            if len(ev.get("reason", "")) < 15: errs.append(f"G4 {name} {i} lý do quá ngắn")
    if errs:
        raise GateError("\n".join(errs))
    return True


# ---------- Ngẫu nhiên tái lập được, cùng thuật toán với trang ----------
def mulberry32(seed):
    s = [seed & 0xFFFFFFFF]
    def imul(a, b): return ((a & 0xFFFFFFFF) * (b & 0xFFFFFFFF)) & 0xFFFFFFFF
    def r():
        s[0] = (s[0] + 0x6D2B79F5) & 0xFFFFFFFF
        t = s[0]
        t = imul(t ^ (t >> 15), 1 | t)
        t = ((t + imul(t ^ (t >> 7), 61 | t)) & 0xFFFFFFFF) ^ t
        return ((t ^ (t >> 14)) & 0xFFFFFFFF) / 4294967296
    return r


def gauss(r):
    u = 0.0
    while u == 0: u = r()
    v = 0.0
    while v == 0: v = r()
    return math.sqrt(-2 * math.log(u)) * math.cos(2 * math.pi * v)


def gamma(a, r):
    if a < 1: return gamma(a + 1, r) * r() ** (1 / a)
    d = a - 1 / 3; c = 1 / math.sqrt(9 * d)
    while True:
        while True:
            x = gauss(r); v = 1 + c * x
            if v > 0: break
        v = v ** 3; u = r()
        if u < 1 - 0.0331 * x ** 4 or math.log(u) < 0.5 * x * x + d * (1 - v + math.log(v)):
            return d * v


def beta(m, k, r):
    a = max(m * k, 0.05); b = max((1 - m) * k, 0.05)
    x = gamma(a, r); y = gamma(b, r)
    return x / (x + y)


# ---------- Mô hình ----------
def lik(T, q, c):
    tb = sum(T) / len(T)
    return [(1 - q) + q * (c * t + (1 - c) * tb) for t in T]


def qof(e):
    return Q[e["tier"]] * (UNCAPTURED if e.get("capture_status") == "uncaptured" else 1)


def posterior(events, L, cand, lam, literal=False):
    lp = [math.log(L["priors"][w]) for w in WORLDS]
    for e in events:
        T = L["events"][e["id"]]["T"]
        q = 1.0 if literal else qof(e)
        c = 1.0 if literal or e["kind"] == "act" else cand[e["actor"]]
        w = 1.0 if literal else lam
        for j, l in enumerate(lik(T, q, c)):
            lp[j] += w * math.log(l)
    mx = max(lp); ex = [math.exp(x - mx) for x in lp]; z = sum(ex)
    return [x / z for x in ex]


def predict_one(events, L):
    r = mulberry32(PARAMS["seed"]); k = PARAMS["concentration"]; N = PARAMS["samples"]
    actors = list(L["candor"].keys()); samp = [[] for _ in WORLDS]
    for _ in range(N):
        cand = {a: beta(L["candor"][a]["c"], k, r) for a in actors}
        lam = beta(PARAMS["lambda_mean"], k, r)
        for j, v in enumerate(posterior(events, L, cand, lam)):
            samp[j].append(v)
    mean = [sum(s) / N for s in samp]; z = sum(mean); mean = [m / z for m in mean]
    qt = []
    for s in samp:
        s = sorted(s); qt.append([s[int(N * 0.1)], s[int(N * 0.9)]])
    mc = {a: L["candor"][a]["c"] for a in actors}
    info = {}
    for e in events:
        c = 1.0 if e["kind"] == "act" else mc[e["actor"]]
        l = lik(L["events"][e["id"]]["T"], qof(e), c)
        info[e["id"]] = {"nats": math.log(max(l) / min(l)), "pushes": WORLDS[l.index(max(l))]}
    return {"motive": mean, "band": qt, "literal": posterior(events, L, None, 1, literal=True),
            "prior": [L["priors"][w] for w in WORLDS], "info": info}


def bundle_hash(b):
    core = {k: b[k] for k in ("worlds", "actors", "events", "manifest", "labels")}
    return hashlib.sha256(json.dumps(core, sort_keys=True, ensure_ascii=False, default=str).encode()).hexdigest()


def predict(b):
    ev = b["events"]["events"]
    per = {name: predict_one(ev, L) for name, L in b["labels"].items()}
    blind = [n for n, L in b["labels"].items() if L.get("blind")]
    pool = lambda key: [sum(per[n][key][j] for n in blind) / len(blind) for j in range(5)] if blind else None
    return {"worlds": WORLDS, "params": PARAMS, "per_labeler": per, "blind_labelers": blind,
            "ensemble": {"motive": pool("motive"), "literal": pool("literal"), "prior": pool("prior")},
            "bundle_sha256": bundle_hash(b)}


def brier(pv, truth):
    return sum((pv[j] - (1.0 if w == truth else 0.0)) ** 2 for j, w in enumerate(WORLDS))


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "gates"
    b = load()
    gates(b); print("Cổng G1 đến G4: đạt.", len(b["events"]["events"]), "sự kiện,", len(b["labels"]), "bộ nhãn.")
    if cmd in ("predict", "freeze"):
        out = predict(b)
        os.makedirs(p("build"), exist_ok=True)
        json.dump(out, open(p("build", "predictions.json"), "w"), ensure_ascii=False, indent=1)
        public = {"worlds": b["worlds"], "actors": b["actors"], "events": b["events"], "labels": b["labels"],
                  "manifest": b["manifest"], "predictions": out}
        json.dump(public, open(p("build", "bundle.json"), "w"), ensure_ascii=False, default=str)
        e = out["ensemble"]
        fmt = lambda v: " ".join(f"{w}={x:.3f}" for w, x in zip(WORLDS, v)) if v else "chưa có nhãn mù"
        print("Gộp theo động cơ:", fmt(e["motive"]))
        print("Gộp nghĩa đen:  ", fmt(e["literal"]))
        print("Prior gộp:      ", fmt(e["prior"]))
        print("bundle_sha256:", out["bundle_sha256"])
    if cmd == "freeze":
        now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        out["frozen_at"] = now
        os.makedirs(p("freeze"), exist_ok=True)
        core = {k: b[k] for k in ("worlds", "actors", "events", "manifest", "labels")}
        bf = f"bundle_{now.replace(':', '')}.json"
        json.dump(core, open(p("freeze", bf), "w"), ensure_ascii=False, sort_keys=True, default=str)
        out["bundle_file"] = bf
        fp = p("freeze", f"predictions_{now.replace(':', '')}.json")
        txt = json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True)
        open(fp, "w").write(txt)
        h = hashlib.sha256(txt.encode()).hexdigest()
        open(p("freeze", "FROZEN.txt"), "a").write(f"{now}  {os.path.basename(fp)}  sha256={h}  bundle={out['bundle_sha256']}\n")
        print("Đóng băng:", os.path.basename(fp), "sha256", h)
    if cmd == "score":
        truth = sys.argv[2]
        fzs = sorted(glob.glob(p("freeze", "predictions_*.json")))
        fz = fzs[int(sys.argv[3]) - 1] if len(sys.argv) > 3 else fzs[0]
        out = json.load(open(fz))
        bf = p("freeze", out.get("bundle_file", "bundle_r1.json"))
        if hashlib.sha256(open(bf, "rb").read()).hexdigest() != out["bundle_sha256"]:
            raise GateError("G5 gói đã lưu không khớp hash ghi trong bản đóng băng. Dừng.")
        e = out["ensemble"]
        print("Thế giới thật:", truth, "| bản đóng băng", os.path.basename(fz))
        for k in ("motive", "literal", "prior"):
            print(f"  Brier {k:8s} {brier(e[k], truth):.4f}")
        for n, r in out["per_labeler"].items():
            print(f"  {n:10s} động cơ {brier(r['motive'], truth):.4f}  nghĩa đen {brier(r['literal'], truth):.4f}")


if __name__ == "__main__":
    try:
        main()
    except GateError as g:
        print("CỔNG CHẶN:\n" + str(g)); sys.exit(1)
