"""연구실 캐릭터 자료(fruitfly-lab-expressions, ahnboat_lab_explainer)에서 이 페이지가 쓰는 그림만 골라 작게 만든다.
usage: python3 build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>
"""
import json, os, shutil, sys
from PIL import Image
FX, PK = sys.argv[1], sys.argv[2]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "assets")
CP = os.path.join(PK, "packs/character/character_pack")
def small(src, dst, h=None, w=None, q=82):
    im = Image.open(src).convert("RGBA")
    if h: im = im.resize((round(im.width*h/im.height), h), Image.LANCZOS)
    if w: im = im.resize((w, round(im.height*w/im.width)), Image.LANCZOS)
    im.save(dst, "WEBP", quality=q, method=6)
# 1) 표정 (말풍선): 뜻 이름 키 → 팩 그림
em = json.load(open(os.path.join(CP, "expression_map.json")))
keys = ("doc_front doc_board doc_think doc_magic doc_judge asst_smile asst_report asst_spark asst_shock asst_firm fly_point fly_magnify fly_type fly_arms fly_coffee "
        "robo_smile robo_calc robo_happy robo_wow robo_blush sia_smile sia_explain sia_think sia_doze sia_shock sia_proud sia_signal sia_guide "
        "moa_smile moa_tea moa_cheer moa_report moa_sparkle moa_shock moa_think moa_ok moa_guide").split()
for k in keys:
    src = em[k]["key"]; who = src.split("_")[0]
    shutil.copy(os.path.join(CP, f"webp/192/{who}/{src}.webp"), os.path.join(A, "chars", k + ".webp"))
X = {"smile": "e13", "joy": "e01", "think": "e09", "proud": "e16", "shock": "e24", "wow": "e04", "fluster": "e15", "sad": "e02", "angry": "e03"}
for x in ("x1", "x2", "x3"):
    for k, e in X.items():
        shutil.copy(os.path.join(CP, f"webp/192/{x}/{x}_{e}.webp"), os.path.join(A, "chars", f"{x}_{k}.webp"))
# 2) 동작 스트립 (8프레임 가로 띠)
mm = json.load(open(os.path.join(PK, "packs/character/motion_pack/motion_map.json")))
MOT = {}
for sh in ("D1", "A1", "F1", "R1", "S1", "M1", "X1A", "X2A", "X3A", "S14", "M14"):
    s = mm["sheets"][sh]; st = s["strips"]["128"]
    shutil.copy(os.path.join(PK, "packs/character/motion_pack", st["file"]), os.path.join(A, "motion", sh + ".webp"))
    MOT[sh] = {"who": s["who"], "title": s["title"], "n": s["n"], "fw": st["fw"], "fh": st["fh"]}
json.dump(MOT, open(os.path.join(A, "motion", "motion.json"), "w"), ensure_ascii=False, indent=1)
# 3) 3D 설정 화면
D3 = {"doctor": "doc", "haru": "asst", "fruitfly": "fly", "jupanbot": "robo", "sia": "sia", "moa": "moa", "x1": "x1", "x2": "x2", "x3": "x3"}
for slug, k in D3.items():
    for pose in ("pose_explain", "pose_idle", "pose_cheer", "pose_think"):
        small(os.path.join(FX, f"images/3d/{slug}/{pose}.webp"), os.path.join(A, "3d", f"{k}_{pose[5:]}.webp"), h=240)
for d in range(8):
    small(os.path.join(FX, f"images/3d/sia/turn_e08_d{d}.webp"), os.path.join(A, "3d", f"sia_turn_{d}.webp"), h=200)
# 4) 공장 복장·동작
FAC = {"doctor": ["U01_shopfloor", "P05_mes_tablet", "P01_tbm", "P15_approve"], "haru": ["U03_heat", "P13_ir_thermometer", "P01_tbm", "P09_handover"],
       "fruitfly": ["U04_maintenance", "P07_wrench", "P01_tbm", "P04_magnifier"], "jupanbot": ["U06_supervisor", "P10_spc_chart", "P01_tbm"],
       "sia": ["U02_cleanroom", "P11_teach_pendant", "P01_tbm"], "moa": ["U07_foodhygiene", "P14_reject_tag", "P01_tbm"]}
for slug, lst in FAC.items():
    for n in lst: small(os.path.join(FX, f"images/factory/{slug}/{n}.png"), os.path.join(A, "factory", f"{D3[slug]}_{n[:3]}.webp"), h=260)
# 앨범용: 하루 복장 8종, 주판봇 동작 16종
for n in sorted(os.listdir(os.path.join(FX, "images/factory/haru"))):
    if n.startswith("U"): small(os.path.join(FX, "images/factory/haru", n), os.path.join(A, "factory", "album_haru_" + n[:3] + ".webp"), h=200)
for n in sorted(os.listdir(os.path.join(FX, "images/factory/jupanbot"))):
    if n.startswith("P"): small(os.path.join(FX, "images/factory/jupanbot", n), os.path.join(A, "factory", "album_robo_" + n[:3] + ".webp"), h=200)
# 5) 헤어 어레인지 20종 (하루 앞모습)
for n in sorted(os.listdir(os.path.join(FX, "images/hair/haru"))):
    if n.endswith("_front.png"): small(os.path.join(FX, "images/hair/haru", n), os.path.join(A, "hair", n[:3] + ".webp"), h=180)
# 6) 표정 24종 (모아)
for n in sorted(os.listdir(os.path.join(CP, "webp/96/moa"))): shutil.copy(os.path.join(CP, "webp/96/moa", n), os.path.join(A, "expr", n))
# 7) 시리즈 장면 그림
for n in sorted(os.listdir(os.path.join(FX, "images/scenes/optimization_first_step"))):
    small(os.path.join(FX, "images/scenes/optimization_first_step", n), os.path.join(A, "scenes", n), w=640, q=78)
print("ok")
