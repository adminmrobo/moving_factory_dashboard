"""카드 코드를 실제로 실행해 출력·GIF 를 만들고 index.html 과 dashboards/*.html 을 조립한다.
usage: python3 build/build.py [card_id ...]
"""
import contextlib, io, json, os, re, shutil, sys, tempfile, traceback
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import animation

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "assets", "img")
sys.path.insert(0, os.path.join(ROOT, "build"))
from cards import CARDS, CASES, CHECK_COMMON
animation.Animation.to_jshtml = lambda self, *a, **k: ""
CIRC = "①②③④⑤⑥⑦⑧"
BL = re.compile(r"⟦(.*?)⟧")

def split_code(src):
    answers = BL.findall(src)
    n = iter(range(len(answers)))
    skel = BL.sub(lambda m: "___" + CIRC[next(n)], src)
    return BL.sub(lambda m: m.group(1), src), skel, answers

def jsonable(v):
    if isinstance(v, np.ndarray): return np.round(v, 4).tolist() if v.dtype.kind == "f" else v.tolist()
    if hasattr(v, "item"): return v.item()
    return v

def run(c):
    cid = c["id"]; out = dict(c)
    full, skel, ans = split_code(c["code"])
    assert len(ans) == len(c["blanks"]), (cid, len(ans), len(c["blanks"]))
    out.update(code=full, skel=skel, answers=ans)
    ns = {"__name__": "__main__"}; buf = io.StringIO(); tmp = tempfile.mkdtemp(); cwd = os.getcwd()
    plt.close("all"); plt.rcParams.update(matplotlib.rcParamsDefault)
    shows = []; orig = plt.show; plt.show = lambda *a, **k: shows.extend(plt.get_fignums())
    try:
        os.chdir(tmp)
        with contextlib.redirect_stdout(buf):
            exec(compile(full.replace("from IPython.display import HTML", "HTML = lambda *a, **k: None"), cid, "exec"), ns)
        ani = ns.get("ani"); dst = None
        if os.path.exists("report.gif"):
            dst = cid + ".gif"; shutil.copy("report.gif", os.path.join(IMG, dst))
        elif ani is not None:
            dst = cid + ".gif"; ani.save(os.path.join(IMG, dst), writer=animation.PillowWriter(fps=25), dpi=c.get("gif_dpi", 56))
        elif shows or plt.get_fignums():
            dst = cid + ".png"
            plt.figure((shows or plt.get_fignums())[0]).savefig(os.path.join(IMG, dst), dpi=80, bbox_inches="tight", facecolor="white")
    finally:
        os.chdir(cwd); plt.show = orig; plt.close("all")
    out["output"] = buf.getvalue().rstrip("\n")
    out["img"] = "assets/img/" + dst if dst else ""
    out["data"] = {k: jsonable(ns[k]) for k in c.get("export", [])}
    out["check"] = CHECK_COMMON + c.get("check", [])
    return out

def main(only):
    os.makedirs(IMG, exist_ok=True)
    res, bad = [], []
    for c in CARDS:
        if only and c["id"] not in only: continue
        try:
            r = run(c); res.append(r)
            sz = os.path.getsize(os.path.join(ROOT, r["img"])) // 1024 if r["img"] else 0
            print("ok  ", c["id"], r["img"], sz, "KB")
        except Exception:
            bad.append(c["id"]); print("FAIL", c["id"]); traceback.print_exc()
    if only:
        for r in res: print("----", r["id"]); print(r["output"])
        return bad
    lab = open(os.path.join(ROOT, "build", "lab.js"), encoding="utf-8").read()
    meta = {"cases": CASES, "motion": json.load(open(os.path.join(ROOT, "assets", "motion", "motion.json")))}
    def fill(tpl, cards):
        data = json.dumps(cards, ensure_ascii=False).replace("</", "<\\/")
        return (tpl.replace("__LAB_JS__", lab).replace("__CARD_DATA__", data)
                   .replace("__META__", json.dumps(meta, ensure_ascii=False)).replace("__CARD_COUNT__", str(len(cards))))
    tpl = open(os.path.join(ROOT, "build", "template.html"), encoding="utf-8").read()
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(fill(tpl, res))
    dt = open(os.path.join(ROOT, "build", "template_dash.html"), encoding="utf-8").read()
    os.makedirs(os.path.join(ROOT, "dashboards"), exist_ok=True)
    for i, r in enumerate(res):   # 프롬프트 ② 예시: 카드 하나짜리 독립 HTML (그림 파일 없이 열린다)
        slim = {k: r[k] for k in ("id", "title", "case", "lab", "mission", "data", "output")}
        html = fill(dt, [slim]).replace("__NUM__", f"{i+1:02d}").replace("__TITLE__", r["title"])
        open(os.path.join(ROOT, "dashboards", f"{i+1:02d}_{r['id']}.html"), "w", encoding="utf-8").write(html)
    print(len(res), "cards -> index.html + dashboards/ | fail:", bad)
    return bad

if __name__ == "__main__":
    sys.exit(1 if main(set(sys.argv[1:])) else 0)
