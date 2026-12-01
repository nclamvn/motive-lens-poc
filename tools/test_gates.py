"""Bài kiểm răng: mỗi cổng phải cắn khi dữ liệu bị làm hỏng có chủ đích."""
import copy, json, os, shutil, sys, tempfile
sys.path.insert(0, os.path.dirname(__file__))
import engine

def bites(name, mutate, expect):
    tmp = tempfile.mkdtemp(); shutil.copytree(engine.ROOT, tmp, dirs_exist_ok=True,
        ignore=shutil.ignore_patterns('.git', 'build', 'freeze', 'site'))
    mutate(tmp)
    try:
        engine.gates(engine.load(tmp), tmp)
    except engine.GateError as g:
        ok = expect in str(g); print(("CẮN " if ok else "SAI CHỖ ") + name); return ok
    finally:
        shutil.rmtree(tmp)
    print("KHÔNG CẮN " + name); return False

def edit_events(f):
    def m(tmp):
        p = os.path.join(tmp, 'data/events.yaml'); y = engine.yaml.safe_load(open(p)); f(y['events'])
        engine.yaml.safe_dump(y, open(p, 'w'), allow_unicode=True)
    return m

def edit_label(f):
    def m(tmp):
        p = os.path.join(tmp, 'labels/A.json'); j = json.load(open(p)); f(j); json.dump(j, open(p, 'w'))
    return m

def drift(tmp):
    open(os.path.join(tmp, 'capture/raw/C01.html'), 'a').write('<!-- sửa lén -->')

tests = [
 ("G1 tác nhân lạ", edit_events(lambda e: e[0].update(actor='ai_do')), "G1"),
 ("G1 tầng sai", edit_events(lambda e: e[0].update(tier='Z')), "G1"),
 ("G2 tầng P không bản chụp", edit_events(lambda e: e[3].update(capture=[])), "G2"),
 *([("G3 drift bản chụp", drift, "G3 drift")] if os.path.isdir(os.path.join(engine.ROOT, 'capture/raw')) else []),
 ("G4 prior lệch", edit_label(lambda j: j['priors'].update(W0=0.9)), "G4"),
 ("G4 thiếu lý do", edit_label(lambda j: j['events']['E07'].update(reason='ngắn')), "G4"),
 ("G4 T ngoài khoảng", edit_label(lambda j: j['events']['E07'].update(T=[0, .5, .5, .5, .5])), "G4"),
]
ok = all([bites(*t) for t in tests])
def test_g7_no_future_leak():
    import sys as _s
    _s.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
    from engine_v2 import dynamic_prior
    _, i4 = dynamic_prior("2026-11-30T15:44:53Z", [0.55, 0.275, 0.1, 0.055, 0.02])
    _, iafter = dynamic_prior("2026-11-30T23:00:00Z", [0.55, 0.275, 0.1, 0.055, 0.02])
    assert "B07" not in i4["used"], "G7 để lọt B07 vào vòng 4"
    assert "B07" in iafter["used"], "G7 loại nhầm B07 sau khi đã đăng"
    print("CẮN G7 rò tương lai")


try:
    test_g7_no_future_leak()
except AssertionError as ex:
    print("G7 KHÔNG CẮN:", ex); ok = False
print("Tất cả cổng đều có răng." if ok else "CÓ CỔNG KHÔNG CẮN."); sys.exit(0 if ok else 1)
