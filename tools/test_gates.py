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
print("Tất cả cổng đều có răng." if ok else "CÓ CỔNG KHÔNG CẮN."); sys.exit(0 if ok else 1)
