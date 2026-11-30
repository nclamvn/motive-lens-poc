"""Lập capture/manifest.yaml từ capture/raw. Chạy một lần sau khi chụp; về sau chỉ được append."""
import hashlib, os, yaml, sys
SRC = {
 "C01": ("https://cirg.org/", "ok"), "C02": ("https://cirg.org/statements/1/", "ok"),
 "C03": ("https://latticefrontier.org/", "ok"), "C04": ("https://scottaaronson.blog/?p=10387", "ok"),
 "C05": ("https://scottaaronson.blog/?p=10379", "ok"), "C06": ("https://scottaaronson.blog/?p=10362", "ok"),
 "C07": ("https://officechai.com/ai/mit-workshop-panel-titled-understanding-the-anthropic-results-was-quietly-renamed-discussion-fuelling-rumours-of-an-ai-cryptography-breakthrough/", "ok"),
 "C08": ("https://www.tokenpost.com/news/technology/64654", "ok"),
 "C09": ("https://www.nacionale.com/en/articles/did-anthropic-break-encryption-steve-weis-cirg-post-not-announcement", "blocked: trang chặn Cloudflare, không dùng"),
 "C10": ("https://pressinsider.com/technology/bank-of-england-ai-quantum-encryption-risk/", "ok"),
 "C11": ("https://en.wikipedia.org/wiki/RSA_numbers", "ok"),
 "C12": ("https://digg.com/ai/svwxs8s4", "ok"),
 "C13": ("https://github.com/zkpstandard/latticefrontier (git log -p sau khi clone)", "ok"),
}
CAPTURED_AT = sys.argv[1]
out = []
for cid, (url, status) in SRC.items():
    files = sorted(f for f in os.listdir("capture/raw") if f.startswith(cid))
    out.append({"id": cid, "url": url, "captured_at": CAPTURED_AT, "method": "git clone" if cid == "C13" else "curl raw",
                "status": status,
                "files": [{"name": f, "bytes": os.path.getsize(f"capture/raw/{f}"),
                           "sha256": hashlib.sha256(open(f"capture/raw/{f}", "rb").read()).hexdigest()} for f in files]})
yaml.safe_dump({"version": 1, "captures": out}, open("capture/manifest.yaml", "w"), allow_unicode=True, sort_keys=False)
print(len(out), "captures")
