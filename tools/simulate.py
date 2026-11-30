"""Chạy thử trọn quy trình với các vai giả lập. Không chạm labels/ và freeze/.

python3 tools/simulate.py   đọc sim/labels, sim/key, sim/adjudication; ghi sim/report.json và sim/REPORT.md
"""
import glob, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import engine

W = engine.WORLDS
R = engine.ROOT


def sim_path(*a):
    return os.path.join(R, "sim", *a)


def main():
    b = engine.load()
    fz = sorted(glob.glob(os.path.join(R, "freeze", "predictions_*.json")))[0]
    frozen = json.load(open(fz))
    preds = {"Gộp theo động cơ (đóng băng)": frozen["ensemble"]["motive"],
             "Gộp nghĩa đen (đóng băng)": frozen["ensemble"]["literal"],
             "Prior gộp": frozen["ensemble"]["prior"]}
    for n, r in frozen["per_labeler"].items():
        preds[f"{n} động cơ"] = r["motive"]; preds[f"{n} nghĩa đen"] = r["literal"]
    sims = {}
    for f in sorted(glob.glob(sim_path("labels", "*.json"))):
        L = json.load(open(f)); name = os.path.basename(f)[:-5]
        tmp = {"labels": {name: L}, **{k: b[k] for k in ("worlds", "actors", "events", "manifest")}}
        engine.gates(tmp)
        r = engine.predict_one(b["events"]["events"], L)
        sims[name] = r
        preds[f"{name} động cơ (giả lập)"] = r["motive"]; preds[f"{name} nghĩa đen (giả lập)"] = r["literal"]
    matrix = {k: {w: engine.brier(v, w) for w in W} for k, v in preds.items()}
    ens = frozen["ensemble"]["motive"]
    expected = {k: sum(ens[j] * matrix[k][w] for j, w in enumerate(W)) for k in preds}
    adj = {}
    key_f, adj_f = sim_path("key", "answer_key.json"), sim_path("adjudication", "rulings.json")
    if os.path.exists(key_f) and os.path.exists(adj_f):
        key, rul = json.load(open(key_f)), json.load(open(adj_f))
        rows = []
        for s, k in sorted(key.items()):
            rr = rul.get(s, {})
            rows.append({"statement": s, "intended": k["intended"], "edge": k.get("edge_case", False),
                         "ruled": rr.get("world"), "confidence": rr.get("confidence"),
                         "match": rr.get("world") == k["intended"], "ambiguity": rr.get("ambiguity", "")})
        clear = [r for r in rows if not r["edge"]]; edge = [r for r in rows if r["edge"]]
        adj = {"rows": rows, "clear_match": f"{sum(r['match'] for r in clear)}/{len(clear)}",
               "edge_match": f"{sum(r['match'] for r in edge)}/{len(edge)}",
               "criteria_notes": rul.get("_criteria_notes", [])}
    out = {"frozen_file": os.path.basename(fz), "bundle_sha256": frozen["bundle_sha256"],
           "predictions": preds, "brier_matrix": matrix, "expected_brier_under_frozen_ensemble": expected,
           "adjudication": adj}
    json.dump(out, open(sim_path("report.json"), "w"), ensure_ascii=False, indent=1)
    f = lambda v: " ".join(f"{x*100:4.0f}%" for x in v)
    lines = ["# Báo cáo chạy thử trọn quy trình (giả lập)", "",
             f"Bản đóng băng: {out['frozen_file']}. Không phần nào của báo cáo này thay đổi bản đóng băng.", "",
             "## Dự báo", "", "| Bộ dự báo | W0 | W1 | W2 | W3 | W4 |", "|---|---|---|---|---|---|"]
    lines += [f"| {k} | " + " | ".join(f"{x*100:.0f}%" for x in v) + " |" for k, v in preds.items()]
    lines += ["", "## Điểm Brier nếu thế giới thật là", "", "Thấp hơn là tốt hơn. Tối đa 2.", "",
              "| Bộ dự báo | W0 | W1 | W2 | W3 | W4 | Kỳ vọng |", "|---|---|---|---|---|---|---|"]
    lines += [f"| {k} | " + " | ".join(f"{matrix[k][w]:.3f}" for w in W) + f" | {expected[k]:.3f} |" for k in preds]
    if adj:
        lines += ["", "## Trọng tài mù", "", f"Ca rõ khớp khóa: {adj['clear_match']}. Ca mập mờ khớp khóa: {adj['edge_match']}.", "",
                  "| Tuyên bố | Ý định | Mập mờ | Trọng tài | Tin chắc | Khớp |", "|---|---|---|---|---|---|"]
        lines += [f"| {r['statement']} | {r['intended']} | {'có' if r['edge'] else ''} | {r['ruled']} | {r['confidence']} | {'có' if r['match'] else 'KHÔNG'} |" for r in adj["rows"]]
        if adj["criteria_notes"]:
            lines += ["", "Ghi chú của trọng tài về tiêu chí:", ""] + [f"- {n}" for n in adj["criteria_notes"]]
    open(sim_path("REPORT.md"), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
