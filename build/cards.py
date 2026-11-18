"""움직이는 공장 대시보드 — 카드 11장 (원본 카드 10장 + 종합 실습).

code 안의 ⟦답⟧ 은 빈칸이다. 페이지의 '① 빈칸 채우기' 에는 ___ 로, '정답 코드'와 빌드 실행에는 답으로 들어간다.
blanks: 빈칸마다 힌트 (순서대로). 차트 글자는 영어(Colab 한글 깨짐 방지), 설명은 중학생도 읽을 수 있는 해요체.
"""

HEAD = '''import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from IPython.display import HTML
'''
TAIL = '''
plt.close()            # Colab 에서 멈춘 그림이 한 장 더 나오지 않게 닫아요
HTML(ani.to_jshtml())  # 재생 버튼이 달린 애니메이션으로 보여 줘요'''

CASES = {
    "sf":     {"name": "스마트팩토리", "en": "Smart factory", "c": "#0b7a86", "icon": "🤖", "desc": "컨베이어와 로봇이 스스로 일하는 자동화 공장. 센서가 쉬지 않고 숫자를 보내요."},
    "cement": {"name": "시멘트 공정", "en": "Cement kiln", "c": "#c2410c", "icon": "🔥", "desc": "길이 60 m 짜리 회전 가마(킬른)에서 원료를 1,450 ℃ 로 구워요. 온도를 지켜보는 게 핵심이에요."},
    "fish":   {"name": "생선 분류", "en": "Fish sorting", "c": "#1f6fd6", "icon": "🐟", "desc": "수산물 선별장. 벨트 위 생선의 무게를 재서 S·M·L 등급 칸으로 보내요."},
    "mfg":    {"name": "스마트 제조", "en": "Smart manufacturing", "c": "#7a3fd6", "icon": "📊", "desc": "생산 관리 사무실. 포장 라인 생산량과 생산일보를 화면과 파일로 만들어요."},
}

CHECK_COMMON = [
    "결과를 ani = FuncAnimation(…) 처럼 변수에 담았나요? (안 담으면 멈춰요)",
    "장면마다 ax.plot 으로 새 선을 그리지 않고 set_… 으로 고치나요?",
    "xlim·ylim(축 범위)을 처음에 고정했나요?",
    "마지막 줄이 HTML(ani.to_jshtml()) 인가요? (Colab 에서 움직이게)",
    "차트 제목·축 글자가 영어인가요? (한글은 Colab 에서 네모로 깨져요)",
]

CARDS = []
def card(**k):
    k.setdefault("export", []); k.setdefault("blanks", []); k.setdefault("check", [])
    CARDS.append(k)

# ───────────── 1 ─────────────
card(
    id="repeat", src="01/10", case="sf", host="doc", pose="factory/doc_U01", motion="D1",
    cmd="FuncAnimation(fig, update, frames=N)",
    title="애니메이션은 같은 그림을 조금씩 고쳐 다시 그리는 것",
    hello="오늘 첫 시간은 제가 맡을게요. 움직이는 그림의 비밀은 딱 하나예요!",
    desc="만화 플립북을 떠올려 보세요. 종이마다 그림이 조금씩 다르고, 빠르게 넘기면 움직여 보여요. "
         "컴퓨터도 똑같아요. 그래프 틀(figure)은 한 번만 만들고, 장면(frame)마다 선의 숫자만 살짝 바꿔 다시 보여 줘요. "
         "스마트팩토리의 컨베이어 모터에 붙은 진동 센서 그래프로 해 볼게요. 장면이 하나 넘어갈 때마다 물결이 Δ 만큼 옆으로 밀려요.",
    points=["그래프 틀은 한 번만 만든다", "update(k) 에서 선의 숫자만 바꾼다", "FuncAnimation 이 장면 번호를 0, 1, 2 … 로 불러 준다"],
    words=[["frame (프레임)", "플립북의 종이 한 장. 장면 하나예요."], ["update", "장면 번호를 받아 그 장면 모습으로 고치는 함수예요."], ["진동 센서", "모터가 떨리는 정도를 숫자로 보내는 장치예요."]],
    code=HEAD + '''
# 컨베이어 모터의 진동 센서 (연습용으로 만든 물결 신호)
t = np.linspace(0, 2*np.pi, 200)                      # 가로축: 시간
fig, ax = plt.subplots(figsize=(6, 3))
line, = ax.plot(t, np.sin(t), color="#0b7a86", lw=2)  # 그래프 틀은 한 번만 만든다
ax.set(xlim=(0, 2*np.pi), ylim=(-1.2, 1.2), title="Conveyor vibration sensor",
       xlabel="time", ylabel="vibration")

N = 40                                 # 장면 수
delta = 2*np.pi / N                    # 한 장면에 밀리는 양
def update(k):                         # k 번째 장면
    line.⟦set_ydata⟧(np.sin(t - k*delta))   # 선의 숫자(y)만 바꾼다
    return line,

ani = ⟦FuncAnimation⟧(fig, update, frames=⟦N⟧, interval=50, blit=True)
print("frames:", N, "| delta:", round(delta, 4), "| one cycle =", round(N*delta, 4), "rad")
''' + TAIL,
    blanks=["있는 선의 y 숫자만 바꾸는 명령 (set_ 으로 시작)", "장면을 차례로 불러 주는 도구 이름 (맨 위 import 줄에 있어요)", "장면 수를 담은 변수 이름 (대문자 한 글자)"],
    lab="repeat",
    mission="Δ 막대를 0.30 이상으로 올려 보세요. 물결이 몇 장면 만에 한 바퀴 도는지 시아가 세어 봅니다.",
    talk=[["doc", "doc_front", "아래 하루 머리 모양 20장도 장면이에요. 한 장씩 넘기면 머리가 바뀌는 애니메이션이 되죠."],
          ["sia", "sia_explain", "그림 한 번, 장면 번호, 숫자 바꾸기. 순서 적어 뒀습니다."],
          ["moa", "moa_sparkle", "센서 물결이 진짜 흘러가요!"]],
    prompt_html='''너는 친절한 웹 개발 선생님이야. 아래 조건으로 HTML 파일 하나를 만들어 줘.
- 주제: 스마트팩토리 컨베이어 모터의 "진동 센서" 실시간 그래프
- 화면: 흰 배경, 위에 제목, 가운데 canvas 선 그래프 1개, 아래에 [재생/멈춤] 버튼과 "밀기 크기 Δ" 슬라이더(0.05~0.6)
- 움직임: 그래프 틀은 한 번만 그리고, 0.05초마다 장면 번호 k를 1씩 올려서 y = sin(x − k·Δ) 로 선만 다시 그려 줘
- 그래프 오른쪽 위에 지금 장면 번호 k 를 크게 보여 줘
- 외부 라이브러리 없이 HTML·CSS·JavaScript 만 써서 파일 하나로 만들어 줘
- 중학생이 읽을 수 있게 코드에 한국어 주석을 달아 줘''',
    prompt_py='''Google Colab 에서 바로 실행되는 파이썬 코드를 써 줘.
- 주제: 스마트팩토리 컨베이어 모터의 진동 센서 그래프가 옆으로 흘러가는 애니메이션
- matplotlib 의 FuncAnimation 을 쓰고, 그래프 틀(fig, ax, line)은 한 번만 만들어 줘
- update(k) 함수에서는 line.set_ydata 로 y 값만 바꿔 줘. 장면은 40개, y = sin(t − k·2π/40)
- 결과는 ani 변수에 담고, 마지막 두 줄은 plt.close() 와 HTML(ani.to_jshtml()) 로 해 줘
- 차트 제목·축 글자는 영어, 코드 주석은 쉬운 한국어로''',
    check=["장면 수 40 과 한 장면에 밀리는 양 2π/40 이 들어 있나요?"],
)

# ───────────── 2 ─────────────
card(
    id="scene", src="02/10", case="cement", host="asst", pose="factory/asst_U03", motion="A1",
    cmd="fig, ax = plt.subplots() · line, = ax.plot(…)",
    title="무대는 한 번만: Figure · Axes · Line2D",
    hello="시멘트 가마 앞이에요. 뜨거우니까 방열복 입고 왔어요! 그래프의 세 부분부터 알아봐요.",
    desc="그래프를 연극 무대라고 생각해 보세요. Figure 는 극장 전체, Axes 는 눈금이 그려진 무대, Line2D 는 무대 위에서 움직일 배우예요. "
         "시멘트 가마(킬른)는 길이가 60 m 쯤 되고, 안쪽 온도는 자리마다 달라요. 가장 뜨거운 곳은 1,450 ℃ 가까이 올라가요. "
         "ax.plot() 은 배우를 '목록'에 담아 주기 때문에 line, = 처럼 콤마로 한 명을 꺼내요. 무대 크기(축 범위)는 처음에 정해 두면 흔들리지 않아요.",
    points=["Figure = 극장, Axes = 무대, Line2D = 배우", "콤마(line, =)는 목록에서 배우 한 명을 꺼낸다", "축 범위를 정해 두면 화면이 흔들리지 않는다"],
    words=[["킬른", "시멘트 원료를 굽는 긴 원통 가마. 천천히 돌아가요."], ["축 범위 (xlim·ylim)", "그래프에 보이는 가로·세로 숫자의 시작과 끝이에요."], ["리스트 (list)", "여러 개를 차례로 담는 상자예요."]],
    code=HEAD + '''
x = np.linspace(0, 60, 300)                           # 킬른 길이 0~60 m
temp = 200 + 1250*np.exp(-((x - 45)/10)**2)           # 연습용 온도 모양 (가장 뜨거운 곳 45 m)

fig, ax = plt.subplots(figsize=(6, 3))                # Figure(극장) 와 Axes(무대)
result = ax.plot(x, temp, color="#c2410c", lw=2)      # 배우가 목록에 담겨 돌아온다
print("ax.plot ->", type(result).__name__, "of", len(result))
line⟦,⟧ = result                                       # 콤마로 배우 한 명 꺼내기
print("line    ->", type(line).__name__)
ax.set(xlim=(0, 60), ylim=(⟦0⟧, 1600), xlabel="kiln position (m)",
       ylabel="temperature (C)", title="Cement kiln temperature")
print("hottest:", round(x[temp.argmax()], 1), "m,", round(temp.max()), "C")
plt.show()''',
    blanks=["목록에서 하나를 꺼내는 기호 한 글자", "온도 축의 시작 숫자 (0 ℃ 부터 보이게)"],
    lab="scene",
    mission="'범위 고정'을 끈 채로 재생해 보세요. 눈금이 춤추는 게 보이면 다시 켜서 멈춰 봅니다.",
    talk=[["asst", "asst_report", "가장 뜨거운 곳은 45 m 근처(44.9 m), 1,450 ℃ 예요. 아래 실행 결과에도 똑같이 나와요."],
          ["moa", "moa_think", "line 뒤에 콤마는 오타 아니에요?"],
          ["asst", "asst_smile", "오타 아니에요. 배우가 목록에 담겨 오니까, 콤마로 한 명을 꺼내는 거예요."]],
    prompt_html='''HTML 파일 하나로 "시멘트 킬른 온도 그래프" 화면을 만들어 줘.
- 흰 배경, 제목 "시멘트 가마 온도"
- canvas 에 가로축 0~60 m(가마 위치), 세로축 0~1600 ℃ 인 선 그래프를 그려 줘. 온도 = 200 + 1250 × exp(−((x−45)/10)²)
- 버튼 3개로 그래프의 세 부분을 강조해 줘: [Figure] 를 누르면 화면 전체에, [Axes] 는 눈금 있는 그래프 칸에, [Line] 은 선에 주황 테두리와 이름표
- "연료량" 슬라이더(0.3~3)로 온도 높이를 바꾸고, "축 범위 고정" 체크박스를 끄면 세로축이 매번 자동으로 다시 맞춰지게 해 줘
- 외부 라이브러리 없이, 한국어 주석, 중학생 눈높이''',
    prompt_py='''Colab 에서 바로 실행되는 matplotlib 코드를 써 줘.
- 시멘트 킬른(길이 0~60 m)의 온도 그래프. 온도 = 200 + 1250*exp(-((x-45)/10)**2)
- fig, ax = plt.subplots() 로 만들고, ax.plot 이 돌려주는 값의 종류와 길이를 print 해 줘
- line, = 처럼 콤마로 선 하나를 꺼내고, 그 종류도 print 해 줘
- 축 범위는 x 0~60, y 0~1600 으로 고정하고, 축 이름·제목은 영어로
- 가장 뜨거운 위치와 온도를 print 해 줘. 주석은 쉬운 한국어로''',
    check=["가장 뜨거운 곳이 45 m, 1,450 ℃ 로 나오나요?"],
)

# ───────────── 3 ─────────────
card(
    id="update", src="03/10", case="cement", host="fly", pose="factory/fly_U04", motion="F1",
    cmd="def update(frame): line.set_ydata(…)",
    title="update 함수: 배우는 그대로, 숫자만 바꾸기",
    hello="정비복 입고 왔어. 가마 속 가장 뜨거운 자리가 왔다 갔다 하는 거, 그거 그릴 거야.",
    desc="원료가 들어오는 속도가 바뀌면 가마에서 가장 뜨거운 자리가 앞뒤로 조금씩 움직여요. "
         "update(frame) 은 장면 번호를 받아서 그 장면의 '뜨거운 자리'를 계산하고, set_ydata 로 이미 있는 선의 숫자만 바꿔요. "
         "장면마다 ax.plot 을 새로 부르면 선이 지워지지 않고 계속 쌓여요. return line, 은 '이 배우가 바뀌었어요'라고 알려 주는 말이에요.",
    points=["frame 번호 → 그 장면의 상태(뜨거운 자리)", "set_ydata 는 있는 선을 고친다 (새 선 X)", "바뀐 배우는 return 으로 알려 준다"],
    words=[["set_ydata", "선의 세로(y) 숫자만 새것으로 바꾸는 명령이에요."], ["return", "함수가 일을 마치고 결과를 돌려주는 말이에요."]],
    code=HEAD + '''
x = np.linspace(0, 60, 300)
def kiln(peak):                                       # 가장 뜨거운 자리가 peak(m) 인 온도
    return 200 + 1250*np.exp(-((x - peak)/10)**2)

fig, ax = plt.subplots(figsize=(6, 3))
line, = ax.plot(x, kiln(45), color="#c2410c", lw=2.5)
ax.set(xlim=(0, 60), ylim=(0, 1600), xlabel="kiln position (m)", ylabel="temperature (C)",
       title="Kiln hot zone moving")

def update(frame):
    peak = 45 + 6*np.sin(2*np.pi*frame/120)           # 뜨거운 자리가 39~51 m 를 오간다
    line.⟦set_ydata⟧(kiln(peak))                       # 있는 선의 숫자만 바꾼다
    return ⟦line⟧,

for f in (0, 30, 60, 90):
    print(f"frame {f:3d} -> hot zone at {45 + 6*np.sin(2*np.pi*f/120):.1f} m")
ani = FuncAnimation(fig, update, frames=⟦120⟧, interval=33, blit=True)
print("lines in ax:", len(ax.lines))
''' + TAIL,
    blanks=["선의 y 숫자만 바꾸는 명령", "바뀐 배우(선) 변수 이름", "장면 수 (뜨거운 자리가 한 번 왕복하는 장면 수)"],
    lab="update",
    mission="'매번 ax.plot (잘못)'으로 바꿔 3초 동안 재생해 보세요. 선이 몇 개까지 쌓이는지 하루가 읽어 줍니다.",
    talk=[["fly", "fly_point", "장면마다 ax.plot 부르면? 지우지도 않고 계속 덧칠해. 3초면 90줄."],
          ["sia", "sia_think", "frame 은 그냥 숫자인데 어떻게 장면이 돼요?"],
          ["fly", "fly_type", "숫자를 '뜨거운 자리'로 바꾸는 식이 update 안에 있어. 숫자 → 상태 → 그림."]],
    prompt_html='''HTML 파일 하나로 "가마 속 뜨거운 자리" 움직이는 그래프를 만들어 줘.
- 흰 배경, canvas 선 그래프(가로 0~60 m, 세로 0~1600 ℃)
- 장면 번호 frame 이 0~119 를 돌고, 뜨거운 자리 peak = 45 + 6·sin(2π·frame/120), 온도 = 200 + 1250·exp(−((x−peak)/10)²)
- 선택 상자 2가지: "선 고치기(옳음)" 는 선 하나만 다시 그리고, "매번 새로 그리기(잘못)" 는 지난 선을 지우지 않고 옅게 쌓아서 선 개수를 화면에 보여 줘
- [재생/멈춤], [한 장면] 버튼과 장면 번호 막대
- 외부 라이브러리 없이, 한국어 주석''',
    prompt_py='''Colab 용 matplotlib 애니메이션 코드를 써 줘.
- 시멘트 킬른 온도 그래프(가로 0~60 m, 세로 0~1600 C)에서 가장 뜨거운 자리 peak 가 45 + 6*sin(2*pi*frame/120) 로 움직이게
- 선은 한 번만 만들고 update 안에서는 line.set_ydata 만 쓰고, return line, 으로 돌려줘
- frames=120, interval=33, blit=True. 장면 0, 30, 60, 90 의 peak 위치를 print 해 줘
- 마지막 두 줄은 plt.close(), HTML(ani.to_jshtml()). 축 글자는 영어, 주석은 쉬운 한국어''',
    check=["update 안에 ax.plot 이 없나요? (있으면 선이 쌓여요)"],
)

# ───────────── 4 ─────────────
card(
    id="funcanim", src="04/10", case="mfg", host="robo", pose="factory/robo_U06", motion="R1",
    cmd="ani = FuncAnimation(fig, update, frames=240, interval=33, blit=True)",
    title="FuncAnimation 으로 연결하고 ani 를 꼭 붙잡기",
    hello="삐빅. 오늘은 생산 관리자 조끼. 포장 라인 상자를 한 장면에 한 칸씩 세어 볼게.",
    desc="FuncAnimation 은 그래프 틀과 update 함수를 이어 주는 '감독'이에요. frames=240 이면 장면 0 부터 239 까지 차례로 찍어요. "
         "interval=33 은 장면 사이를 33 밀리초(0.033초) 쉬라는 뜻이라, 1초에 약 30 장면(30 fps)을 부탁하는 셈이에요. "
         "blit=True 는 바뀐 부분만 다시 그려서 빨라요. 그리고 결과를 ani 같은 변수에 꼭 담아야 해요. 안 담으면 파이썬이 '안 쓰는 물건'으로 치워서 그림이 멈춰요.",
    points=["frames=240 → update 에 0~239 를 넣는다", "interval=33 → 1초에 약 30 장면을 부탁한다", "ani = … 로 붙잡아 둬야 계속 움직인다"],
    words=[["fps", "1초에 보여 주는 장면 수(frames per second)예요."], ["밀리초 (ms)", "1초의 1000분의 1이에요. 33 ms ≈ 0.033초."], ["blit", "바뀐 부분만 다시 그리는 빠른 방법이에요."]],
    code=HEAD + '''
spacing, speed = 1.5, 0.05                            # 상자 사이 간격(m), 한 장면에 움직이는 거리(m)
start = np.arange(8)*spacing                          # 상자 8개의 처음 자리
fig, ax = plt.subplots(figsize=(6, 2.6))
ax.plot([0, 12], [0, 0], color="#555", lw=8)          # 컨베이어 벨트
boxes = ax.scatter(start, np.full(8, 0.4), marker="s", s=300, color="#d98e22")
count = ax.text(0.02, 0.85, "", transform=ax.transAxes, fontsize=12)
ax.set(xlim=(0, 12), ylim=(-1, 1.6), yticks=[], xlabel="line position (m)", title="Packing line")

def update(frame):
    pos = start + frame*speed                         # 장면마다 오른쪽으로
    boxes.set_offsets(np.c_[pos % 12, np.full(8, 0.4)])
    count.set_text(f"packed: {int((pos // 12).sum())}")    # 끝(12 m)을 지난 상자 수
    return boxes, count

ani = ⟦FuncAnimation⟧(fig, update, frames=⟦240⟧, interval=⟦33⟧, blit=True)   # ani 에 담는다!
print("frames 0 ..", 239, "| requested fps =", round(1000/33, 1))
print("one loop =", round(240*33/1000, 2), "s | packed after 240 frames:", int(((start + 239*speed)//12).sum()))
''' + TAIL,
    blanks=["update 와 그래프를 이어 주는 감독 이름", "장면 수 (0~239 까지)", "장면 사이 쉬는 시간 (ms, 약 30 fps)"],
    lab="funcanim",
    mission="interval 을 100 ms 로 바꾸고 '실제 fps' 를 보세요. 그다음 'ani 버리기'를 눌러 무슨 일이 생기는지 확인합니다.",
    talk=[["robo", "robo_calc", "삐빅. 1000 ÷ 33 = 30.3. 1초에 상자 그림 30장 요청."],
          ["moa", "moa_report", "ani = 없이 그냥 FuncAnimation(…) 만 쓰면요?"],
          ["robo", "robo_blush", "…아무도 안 잡고 있으면 청소부가 치워 가. 상자가 그 자리에 멈춰."]],
    prompt_html='''HTML 파일 하나로 "포장 라인 상자 세기" 화면을 만들어 줘.
- 흰 배경, 회색 컨베이어 벨트(0~12 m) 위에 주황 상자 8개가 1.5 m 간격으로 있고, 한 장면마다 0.05 m 씩 오른쪽으로 가. 12 m 를 넘으면 0 m 로 돌아오고 '포장 완료' 숫자가 1 늘어나
- 슬라이더 2개: frames(30~240), interval(10~200 ms). 화면에 "요청 fps = 1000 / interval" 과 실제로 측정한 fps 를 함께 보여 줘
- 아래에 장면 번호 띠(칸 frames 개)를 그리고 지금 장면 칸을 빨갛게
- [ani 버리기] 버튼을 누르면 그림이 멈추고 "멈춤: 아무도 붙잡고 있지 않아요" 라고 표시, [다시 담기] 로 살아나게
- 외부 라이브러리 없이, 한국어 주석''',
    prompt_py='''Colab 용 matplotlib 애니메이션 코드를 써 줘.
- 포장 라인: 회색 벨트(0~12 m) 위 주황 네모 상자 8개(간격 1.5 m)가 한 장면에 0.05 m 씩 오른쪽으로 이동, 12 m 를 넘으면 처음으로 (나머지 연산 %)
- 상자는 ax.scatter 로 한 번만 만들고 update 에서는 set_offsets 로 자리만 바꿔 줘
- 왼쪽 위 글자로 12 m 를 지난 상자 수(packed)를 보여 줘
- ani = FuncAnimation(fig, update, frames=240, interval=33, blit=True). 요청 fps 를 print
- 마지막 두 줄은 plt.close(), HTML(ani.to_jshtml()). 축 글자는 영어, 주석은 쉬운 한국어''',
    check=["상자를 scatter 로 한 번 만들고 set_offsets 로 옮기나요?"],
)

# ───────────── 5 ─────────────
card(
    id="loop", src="05/10", case="sf", host="sia", pose="factory/sia_U02", motion="S1",
    cmd="phase = 2*np.pi*np.arange(N)/N",
    title="시간과 반복: 끊김 없이 한 바퀴 돌리기",
    hello="방진복 차림으로 왔습니다. 로봇 팔 모터가 한 바퀴 도는 모습을 순서대로 정리해 드릴게요.",
    desc="저장한 영상의 길이는 장면 수 ÷ fps 예요. 120 장면을 1초에 30 장면씩 보여 주면 4초죠. "
         "모터 각도를 np.arange(N)/N 으로 나누면 0° 부터 360° 바로 앞까지 120 칸이 생겨요. 마지막 다음에 다시 0° 가 와도 자연스럽게 이어져요. "
         "np.linspace(0, 2π, N) 은 끝(360°)까지 넣어서, 0° 와 360°(같은 모습)가 두 번 연달아 나와 한 번 '멈칫'해요. "
         "제 3D 모델이 8방향으로 도는 그림(오른쪽 위)도 8장 → 다시 1장째로 이어지는 같은 원리예요.",
    points=["영상 길이 = 장면 수 ÷ fps = 120 ÷ 30 = 4초", "끝점(360°)은 빼야 반복이 매끈하다", "화면 간격 목표 = 1000 ÷ fps ms"],
    words=[["위상 (phase)", "한 바퀴 중 지금 어디쯤인지 나타내는 각도예요. 2π = 360°."], ["np.arange(N)", "0, 1, 2, …, N−1 을 만들어요. N 은 안 들어가요."], ["np.linspace(a, b, N)", "a 부터 b 까지(b 포함) N 칸으로 나눠요."]],
    code=HEAD + '''
fps, N = 30, 120
phase = 2*np.pi*np.arange(N) / ⟦N⟧                   # 끝점(2π)을 빼고 120 칸
bad = np.linspace(0, 2*np.pi, N)                      # 끝점을 넣으면?
print("duration =", N/fps, "s")
print("good: last angle =", round(np.degrees(phase[-1]), 1), "deg")
print("bad : last angle =", round(np.degrees(bad[-1]), 1), "deg -> same picture as frame 0")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(7, 3.2))
th = np.linspace(0, 2*np.pi, 100)
a1.plot(np.cos(th), np.sin(th), color="#0b7a86")
arm, = a1.plot([], [], lw=4, color="#1C2620")
tip, = a1.plot([], [], "o", ms=10, color="#c93030")
a1.set(xlim=(-1.3, 1.3), ylim=(-1.3, 1.3), aspect="equal", title="Robot arm motor")
t = np.linspace(0, 2*np.pi, 200)
wave, = a2.plot(t, np.sin(t), color="#0b7a86", lw=2)
a2.set(xlim=(0, 2*np.pi), ylim=(-1.2, 1.2), title="Position sensor")
fig.tight_layout()

def update(frame):
    p = phase[⟦frame⟧]                               # 이 장면의 각도
    arm.set_data([0, np.cos(p)], [0, np.sin(p)])
    tip.set_data([np.cos(p)], [np.sin(p)])
    wave.set_ydata(np.sin(t - p))
    return arm, tip, wave

ani = FuncAnimation(fig, update, frames=N, interval=⟦1000/fps⟧, blit=True)
''' + TAIL,
    blanks=["나누는 수: 전체 장면 수 (끝점을 빼려면 N−1 이 아니라?)", "update 가 받은 장면 번호", "fps 로 장면 간격(ms) 만들기"],
    lab="loop",
    mission="'끝점 포함(linspace)'을 켜고 재생해 보세요. 마지막 칸과 첫 칸이 같은 그림이라 빨갛게 표시되는 걸 모아가 확인합니다.",
    talk=[["sia", "sia_explain", "120 칸이면 한 칸이 3°, 마지막 칸은 357° 예요."],
          ["sia", "sia_doze", "4초짜리를 계속 돌리니까… 조금 졸려요…"],
          ["moa", "moa_cheer", "시아, 저기 한 번 멈칫하는 거 봐요! 끝점 때문이래요."]],
    prompt_html='''HTML 파일 하나로 "로봇 팔 모터 한 바퀴" 화면을 만들어 줘.
- 흰 배경. 왼쪽: 원 위를 도는 로봇 팔(중심에서 바깥 빨간 점까지 선), 오른쪽: 위치 센서 물결 sin(x − 각도)
- 슬라이더: fps(10~60), N 장면 수(60~240). 화면에 "영상 길이 = N ÷ fps 초" 를 보여 줘
- 체크박스 "끝점 포함" 을 켜면 각도를 linspace(0, 2π, N) 처럼 360° 까지 넣고, 아래 장면 띠에서 첫 칸과 마지막 칸을 빨갛게 칠해 "같은 그림" 이라고 알려 줘. 끄면 2π·i/N
- [재생/멈춤], 외부 라이브러리 없이, 한국어 주석''',
    prompt_py='''Colab 용 matplotlib 애니메이션 코드를 써 줘.
- fps=30, N=120. 각도 phase = 2*pi*np.arange(N)/N 로 만들고, linspace(0, 2*pi, N) 을 쓰면 마지막 각도가 몇 도인지도 print 해서 비교해 줘
- 그림 두 칸: 왼쪽은 원 위를 도는 로봇 팔(선 + 끝 점, aspect='equal'), 오른쪽은 sin(t - 각도) 물결
- update(frame) 에서 phase[frame] 을 쓰고 set_data / set_ydata 로만 고쳐 줘. interval=1000/fps
- 영상 길이 N/fps 를 print. 마지막 두 줄 plt.close(), HTML(ani.to_jshtml()). 축 글자는 영어''',
    check=["각도를 np.arange(N)/N 으로 만들었나요? (linspace 면 끝점이 겹쳐요)"],
)

# ───────────── 6 ─────────────
card(
    id="trail", src="06/10", case="fish", host="moa", pose="factory/moa_U07", motion="M1",
    cmd="trail.set_data(px[:i+1], py[:i+1]) · fish.set_data([px[i]], [py[i]])",
    title="점 하나와 꼬리: 생선이 지나온 길 남기기",
    hello="위생복 입고 선별장에 왔어요! 생선 한 마리가 벨트를 타고 칸으로 내려가는 길을 그려 봐요.",
    desc="생선이 벨트를 따라 가다가 미끄럼틀을 타고 B 칸으로 내려가요. 장면마다 생선의 자리(px, py)를 미리 계산해 두고, frames=len(px) 로 전부 돌아요. "
         "꼬리(지나온 길)는 처음부터 지금까지(px[:i+1]), 생선은 지금 자리 하나(px[i])예요. "
         "한 마리여도 set_data 에는 [x], [y] 처럼 대괄호 목록으로 넣어야 해요. 가로세로 비율을 같게(aspect='equal') 해야 미끄럼틀 모양이 찌그러지지 않아요.",
    points=["위치를 미리 계산 → frames=len(px)", "꼬리 = 처음~i, 생선 = i 하나", "한 개여도 [x], [y] 목록으로 넣는다"],
    words=[["슬라이스 px[:i+1]", "목록의 처음부터 i 번째까지 잘라 오기예요."], ["aspect='equal'", "가로 1칸과 세로 1칸 길이를 똑같이 맞추는 설정이에요."]],
    code=HEAD + '''
s = np.linspace(0, 1, 120)                            # 0 → 1 로 가는 진행률 (120 장면)
px = np.where(s < 0.6, s/0.6*6, 6 + (s - 0.6)/0.4*1.5)          # 6 m 까지 벨트, 그다음 미끄럼틀
py = np.where(s < 0.6, 2.0, 2.0 - ((s - 0.6)/0.4)**2*2.0)       # 벨트 높이 2 m 에서 0 m 로

fig, ax = plt.subplots(figsize=(5.4, 3.4))
ax.plot([0, 6], [2, 2], color="#888", lw=8, alpha=.5)            # 벨트
for x0, name in [(3.2, "A"), (6.8, "B")]:
    ax.add_patch(plt.Rectangle((x0, -0.5), 1.4, 0.6, color="#cfe0f7"))
    ax.text(x0 + 0.7, -0.25, name, ha="center", fontsize=12)
trail, = ax.plot([], [], lw=2.5, color="#1f6fd6", label="trail")
fish,  = ax.plot([], [], "o", ms=12, color="#f28c28", label="fish")
ax.set(xlim=(0, 9), ylim=(-0.6, 3), aspect=⟦"equal"⟧, title="Fish sorting line")
ax.legend(loc="upper right", fontsize=8)

def update(i):
    trail.set_data(px[:i+1], py[:i+1])                # 처음부터 i 까지
    fish.set_data(⟦[px[i]]⟧, [py[i]])                 # 한 마리도 목록으로
    return trail, fish

ani = FuncAnimation(fig, update, frames=⟦len(px)⟧, interval=33, blit=True)
print("frames =", len(px), f"| fish at frame 60 = ({px[60]:.2f}, {py[60]:.2f}) m | end = ({px[-1]:.1f}, {py[-1]:.1f}) m")
''' + TAIL,
    blanks=["가로세로 비율을 같게 하는 값 (따옴표 포함)", "지금 생선의 x 자리를 목록으로", "미리 계산한 자리 개수만큼 장면 수"],
    lab="trail",
    mission="꼬리를 '최근 20칸'으로 바꾸고 '비율 같게'를 꺼 보세요. 미끄럼틀이 어떻게 변하는지 시아가 확인합니다.",
    talk=[["moa", "moa_report", "생선 한 마리 자리를 120 장면 치 미리 모아 뒀어요. 그래서 frames=len(px) 예요."],
          ["fly", "fly_point", "한 마리인데 왜 대괄호를 씌워? 그냥 숫자 넣으면?"],
          ["moa", "moa_smile", "set_data 는 '여러 점 목록'을 받는 함수라서, 하나여도 목록 하나로 줘야 해요."]],
    prompt_html='''HTML 파일 하나로 "생선 선별 라인" 애니메이션을 만들어 줘.
- 흰 배경, 가로 0~9 m · 세로 −0.6~3 m 좌표. 회색 벨트(높이 2 m, 0~6 m), 아래에 A·B·C 세 칸(하늘색 네모)
- 주황 동그라미 생선이 120 장면 동안 벨트를 따라 6 m 까지 간 뒤, 포물선 미끄럼틀로 고른 칸에 내려가. 지나온 길은 파란 선(꼬리)
- 선택 상자: 꼬리 길이(전부 / 최근 20칸 / 없음), 목적지 칸(A/B/C). 체크박스 "비율 같게" 를 끄면 그림이 화면 가로로 늘어나 찌그러지게
- [재생/멈춤], 지금 생선 좌표를 아래에 글자로. 외부 라이브러리 없이, 한국어 주석''',
    prompt_py='''Colab 용 matplotlib 애니메이션 코드를 써 줘.
- 생선 한 마리가 벨트(높이 2 m, 0~6 m)를 따라가다 미끄럼틀로 B 칸(x 6.8~8.2 m, 바닥 0 m)에 내려가는 길을 120 장면으로 미리 계산(px, py)
- A·B 칸은 Rectangle 로, 꼬리는 선(trail), 생선은 주황 점(fish). 둘 다 빈 목록으로 한 번만 만들어 줘
- update(i): trail.set_data(px[:i+1], py[:i+1]), fish.set_data([px[i]], [py[i]])
- aspect='equal', frames=len(px). 마지막 두 줄 plt.close(), HTML(ani.to_jshtml()). 축 글자는 영어''',
    check=["생선 한 마리를 [px[i]], [py[i]] 처럼 목록으로 넣었나요?"],
)

# ───────────── 7 ─────────────
card(
    id="multi", src="07/10", case="fish", host="x1", pose="3d/x1_explain", motion="X1A",
    cmd="label = ax.text(…, transform=ax.transAxes) · init_func=init",
    title="배우 여럿: 무게 그래프와 등급 글자를 함께",
    hello="(반짝) 처음 인사드려요. 이름은 아직 비밀이지만, 오늘은 저도 설명할게요. 저울 앞이 제 자리예요.",
    desc="선별장 저울이 생선 40마리의 무게를 차례로 재요. 1.2 kg 이상은 L, 0.7 kg 이상은 M, 그보다 가벼우면 S 등급이에요. "
         "update 하나에서 무게 선과 '몇 번째 생선, 몇 kg, 무슨 등급' 글자를 함께 고쳐요. "
         "글자는 ax.text 로 만들고 transform=ax.transAxes 를 주면 그래프 칸 왼쪽 아래가 (0,0), 오른쪽 위가 (1,1) 인 자리에 고정돼요. "
         "blit=True 일 때는 바뀐 배우를 모두 return 해야 해요. 하나라도 빠뜨리면 그 배우는 화면에서 그대로 얼어 있어요.",
    points=["update 하나로 선과 글자를 함께 고친다", "blit=True 면 바뀐 배우를 '전부' return", "init_func 로 시작 화면을 깨끗하게"],
    words=[["transAxes", "그래프 칸을 (0,0)~(1,1) 로 보는 자리 기준이에요. 데이터 숫자와 상관없이 늘 같은 곳."], ["init_func", "첫 장면 전에 한 번 불리는 '준비' 함수예요."], ["등급", "무게로 나눈 크기 구분 S·M·L 이에요."]],
    code=HEAD + '''
rng = np.random.default_rng(3)
w = rng.normal(0.9, 0.35, 40).clip(0.2, 1.8).round(2)   # 생선 40마리 무게 (kg, 연습용으로 지어낸 값)
def grade(kg):
    return "L" if kg >= 1.2 else ("M" if kg >= 0.7 else "S")

fig, ax = plt.subplots(figsize=(6, 3))
ax.axhline(1.2, color="#c93030", ls="--", lw=1); ax.axhline(0.7, color="#d98e22", ls="--", lw=1)
line, = ax.plot([], [], "o-", ms=4, color="#1f6fd6")
label = ax.text(0.02, 0.88, "", transform=⟦ax.transAxes⟧, fontsize=12, color="#c93030")
ax.set(xlim=(0, 40), ylim=(0, 2), xlabel="fish #", ylabel="weight (kg)", title="Fish grading scale")

def init():
    label.set_text("")
    return line, label

def update(i):
    line.set_data(np.arange(i+1), w[:i+1])
    label.set_text(f"fish {i}: {w[i]} kg -> grade {grade(w[i])}")
    return line, ⟦label⟧                               # 바뀐 배우를 모두 돌려준다

ani = FuncAnimation(fig, update, frames=40, init_func=⟦init⟧, interval=150, blit=True)
g = [grade(k) for k in w]
print("S:", g.count("S"), "| M:", g.count("M"), "| L:", g.count("L"), "| heaviest:", w.max(), "kg")
''' + TAIL,
    blanks=["그래프 칸 기준 자리 (ax 의 무엇?)", "바뀐 두 번째 배우 (글자)", "준비 함수 이름"],
    lab="multi", export=["w"],
    mission="'return 에서 label 빼기'를 켜 보세요. 글자가 얼어붙나요? 다시 끄면 살아나는지 모아와 확인합니다.",
    talk=[["x1", "x1_smile", "선이랑 글자, 배우 둘이에요. 둘 다 출석 명단(return)에 있어야 무대에 올라와요."],
          ["asst", "asst_shock", "어? label 을 return 에서 빼니까 등급 글자가 그대로예요!"],
          ["x1", "x1_joy", "(반짝) 맞아요. 명단에 없으면 다시 그려 주지 않거든요."]],
    prompt_html='''HTML 파일 하나로 "생선 등급 저울" 대시보드를 만들어 줘.
- 흰 배경, 선 그래프(가로 생선 번호 0~40, 세로 무게 0~2 kg). 1.2 kg(빨강), 0.7 kg(주황)에 점선 기준선
- 생선 40마리 무게는 평균 0.9, 퍼짐 0.35 정도로 지어내고(0.2~1.8 kg), 장면마다 한 마리씩 점과 선이 늘어나게
- 그래프 왼쪽 위에 "생선 12: 1.31 kg → L 등급" 같은 글자, 오른쪽에 S·M·L 마릿수 막대
- 체크박스 "글자 갱신 멈추기(return 에서 빼기)" 를 켜면 그래프는 움직이는데 글자만 얼어붙게 해서 blit 실수를 보여 줘
- 외부 라이브러리 없이, 한국어 주석''',
    prompt_py='''Colab 용 matplotlib 애니메이션 코드를 써 줘.
- rng = np.random.default_rng(3) 로 생선 40마리 무게를 normal(0.9, 0.35) 로 만들고 0.2~1.8 로 자른 뒤 소수 둘째 자리까지
- 등급: 1.2 이상 L, 0.7 이상 M, 나머지 S. 두 기준선은 axhline 점선
- 선(line)과 글자(label = ax.text(..., transform=ax.transAxes))를 한 번만 만들고, init 함수와 update 함수에서 둘 다 고친 뒤 return line, label
- FuncAnimation(..., frames=40, init_func=init, interval=150, blit=True). S·M·L 마릿수를 print
- 마지막 두 줄 plt.close(), HTML(ani.to_jshtml()). 그래프 글자는 영어''',
    check=["update 의 return 에 line 과 label 이 둘 다 있나요?"],
)

# ───────────── 8 ─────────────
card(
    id="field", src="08/10", case="cement", host="x2", pose="3d/x2_explain", motion="X2A",
    cmd="im = ax.imshow(…, vmin=150, vmax=350) · im.set_data(…)",
    title="색 지도 전체 움직이기: 가마 겉면 열화상",
    hello="(…) 안경이 반짝이는 쪽이 저예요. 열화상 카메라로 가마 겉면을 볼게요.",
    desc="가마(킬른)는 천천히 돌아가요. 열화상 카메라로 겉면을 찍으면 뜨거운 곳은 빨강, 덜 뜨거운 곳은 파랑으로 보여요. "
         "선 대신 색 지도(imshow) 하나를 배우로 쓰고, 장면마다 im.set_data 로 숫자 표만 바꿔요. "
         "vmin=150, vmax=350 으로 색의 범위를 정해 두면 '빨강 = 350 ℃ 쪽'이 장면마다 똑같아요. "
         "범위를 정하지 않으면 그 장면에서 가장 높은 값이 늘 가장 진한 빨강이 돼서, 온도가 내려가도 색이 그대로라 속기 쉬워요.",
    points=["imshow 한 번, set_data 로 숫자 표만 교체", "가마가 돌면 뜨거운 띠가 옆으로 흐른다", "vmin·vmax 고정 = 장면끼리 색을 비교할 수 있다"],
    words=[["열화상", "온도를 색으로 보여 주는 사진이에요."], ["imshow", "숫자 표(2차원 배열)를 색 칸으로 그리는 명령이에요."], ["vmin·vmax", "가장 파란 색과 가장 빨간 색에 해당하는 숫자예요."]],
    code=HEAD + '''
u = np.linspace(0, 2*np.pi, 100)
X, Y = np.meshgrid(u, u)                              # 가로: 가마 길이 방향, 세로: 둘레 방향
def shell(i):                                         # 겉면 온도 (C, 연습용 모양)
    return 250 + 100*np.sin(X - 0.1*i)*np.cos(Y)

fig, ax = plt.subplots(figsize=(4.6, 4))
im = ax.imshow(shell(0), origin="lower", cmap="coolwarm", vmin=⟦150⟧, vmax=⟦350⟧,
               extent=(0, 60, 0, 360))
fig.colorbar(im, ax=ax, shrink=.8, label="C")
ax.set(xlabel="kiln length (m)", ylabel="around the shell (deg)", title="Kiln shell thermal camera")
ax.set_aspect("auto")

def update(i):
    im.⟦set_data⟧(shell(i))                            # 숫자 표만 바꾼다
    return im,

ani = FuncAnimation(fig, update, frames=63, interval=40, blit=True)
print("grid:", X.shape, "| frame 0 min/max:", round(shell(0).min()), round(shell(0).max()), "C")
''' + TAIL,
    blanks=["가장 파란 색에 해당하는 온도", "가장 빨간 색에 해당하는 온도", "색 지도의 숫자 표를 바꾸는 명령"],
    lab="field", gif_dpi=32,
    mission="'색 범위 고정'을 끄고 열기 세기를 0.3 으로 낮춰 보세요. 온도는 내려갔는데 색은 그대로 진하죠? 초파리가 왜 그런지 묻습니다.",
    talk=[["x2", "x2_think", "(…) 열기를 낮췄는데 색이 똑같으면, 범위 고정을 꺼 둔 거예요."],
          ["fly", "fly_magnify", "온도가 100 도나 내려갔는데 빨강 그대로? 그거 속기 딱 좋네."],
          ["robo", "robo_smile", "삐빅. 색 눈금 150 ~ 350 ℃ 고정 완료."]],
    prompt_html='''HTML 파일 하나로 "시멘트 가마 열화상" 화면을 만들어 줘.
- 흰 배경, 정사각 canvas 에 60×60 칸 색 지도. 값 = 250 + 열기세기×100×sin(x − 속도·장면)×cos(y)  (x, y 는 0~2π)
- 색은 파랑(낮음)–회색–빨강(높음). 오른쪽에 색 막대와 숫자 눈금
- 슬라이더: 속도(0.03~0.3), 열기 세기(0.2~1). 체크박스 "색 범위 고정(150~350 ℃)" 을 끄면 그 장면의 최저·최고값으로 색 범위를 다시 잡아 줘
- 지금 최저·최고 온도를 글자로. [재생/멈춤]. 외부 라이브러리 없이, 한국어 주석''',
    prompt_py='''Colab 용 matplotlib 애니메이션 코드를 써 줘.
- meshgrid 로 100×100 격자를 만들고 겉면 온도 shell(i) = 250 + 100*sin(X - 0.1*i)*cos(Y)
- imshow(cmap='coolwarm', vmin=150, vmax=350, origin='lower', extent=(0, 60, 0, 360)) 를 한 번만, 색 막대(colorbar) 라벨 'C'
- update(i) 에서 im.set_data(shell(i)) 만 하고 return im,
- frames=63, interval=40, blit=True. 첫 장면 최저·최고 온도를 print
- 마지막 두 줄 plt.close(), HTML(ani.to_jshtml()). 그래프 글자는 영어''',
    check=["imshow 에 vmin·vmax 를 넣었나요?"],
)

# ───────────── 9 ─────────────
card(
    id="save", src="09/10", case="mfg", host="x3", pose="3d/x3_explain", motion="X3A",
    cmd="ani.save('report.gif', writer=PillowWriter(fps=30))",
    title="GIF·MP4 로 저장해서 생산일보에 붙이기",
    hello="(딸랑) 노란 방울이 저예요. 움직이는 그래프를 파일로 저장해서 보고서에 붙여 볼게요.",
    desc="교대 근무 8시간 동안 시간마다 만든 개수를 막대로 차오르게 하고, 그걸 GIF 파일로 저장해요. GIF 는 메신저나 보고서에 바로 붙일 수 있어요. "
         "GIF 는 Pillow, MP4 영상은 FFmpeg 이라는 프로그램으로 만들어요(Colab 에는 둘 다 깔려 있어요). "
         "파일 속 재생 속도는 interval 이 아니라 저장할 때의 fps 가 정해요. 120 장면 ÷ 30 fps = 4초예요.",
    points=["GIF = Pillow, MP4 = FFmpeg", "파일 속 속도는 저장 fps 가 정한다 (120 ÷ 30 = 4초)", "plt.show() 보다 저장을 먼저"],
    words=[["GIF", "움직이는 그림 파일. 소리가 없고 어디에나 잘 붙어요."], ["MP4", "동영상 파일. GIF 보다 훨씬 작아요."], ["생산일보", "하루 생산량을 적는 보고서예요."]],
    code='''import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import animation
from matplotlib.animation import FuncAnimation, PillowWriter, FFMpegWriter

hours = np.arange(1, 9)                               # 1~8 시간째
actual = np.array([95, 118, 125, 110, 80, 122, 128, 119])   # 시간당 생산량 (연습용 숫자)
fig, ax = plt.subplots(figsize=(5, 2.8))
bars = ax.bar(hours, np.zeros(8), color="#7a3fd6")
ax.axhline(120, color="#c93030", ls="--", lw=1, label="plan 120 / h")
ax.set(ylim=(0, 150), xlabel="hour", ylabel="units", title="Shift production report")
ax.legend(loc="upper left", fontsize=8)

def update(frame):                                    # 15 장면마다 한 시간씩 차오른다
    for k, b in enumerate(bars):
        b.set_height(actual[k]*np.clip((frame - k*15)/15, 0, 1))
    return bars
ani = FuncAnimation(fig, update, frames=120, interval=33, blit=False)

ani.save("report.gif", writer=⟦PillowWriter⟧(fps=⟦30⟧), dpi=60)          # GIF 저장
print("report.gif:", round(os.path.getsize("report.gif")/1024), "KB")
if animation.writers.is_available("ffmpeg"):                             # MP4 저장
    ani.save("report.mp4", writer=FFMpegWriter(fps=30), dpi=60)
    print("report.mp4:", round(os.path.getsize("report.mp4")/1024), "KB")
print("duration =", 120/30, "s | total =", actual.sum(), "units | plan =", 120*8)
plt.close()
# Colab 왼쪽 폴더 아이콘(파일 창)에서 report.gif 를 내려받아요''',
    blanks=["GIF 를 만드는 저장 도구 이름 (맨 위 import 에 있어요)", "저장 fps (4초짜리가 되려면 120 ÷ ? = 4)"],
    lab="save",
    mission="저장 fps 를 15 로 바꿔 보세요. interval 은 그대로인데 파일 길이가 몇 초가 되는지 주판봇이 계산합니다.",
    talk=[["x3", "x3_proud", "(딸랑) 저장 먼저, 화면 보기는 나중이에요. 파일 이름은 report.gif."],
          ["robo", "robo_calc", "삐빅. 120 ÷ 30 = 4초. 120 ÷ 15 = 8초. 총 897 개, 계획 960 개."],
          ["moa", "moa_ok", "GIF 는 단톡방에 바로 올릴 수 있어서 좋아요."]],
    prompt_html='''HTML 파일 하나로 "교대 생산일보 미리보기" 화면을 만들어 줘.
- 흰 배경, 막대 그래프 두 칸을 나란히: 왼쪽 "화면 재생(interval)", 오른쪽 "저장 파일(fps)"
- 8시간 생산량 [95, 118, 125, 110, 80, 122, 128, 119] 이 120 장면 동안 15 장면마다 한 시간씩 차오르고, 120 에 빨간 점선(계획)
- 슬라이더: frames(60~240), interval(10~200 ms), 저장 fps(5~60). 두 칸이 서로 다른 속도로 움직이게 하고 "파일 길이 = frames ÷ fps 초", "화면 한 바퀴 = frames × interval ÷ 1000 초" 를 글자로
- 외부 라이브러리 없이, 한국어 주석''',
    prompt_py='''Colab 용 matplotlib 코드를 써 줘.
- 8시간 생산량 [95, 118, 125, 110, 80, 122, 128, 119] 막대가 120 장면 동안 15 장면마다 한 시간씩 차오르는 애니메이션, 계획 120 은 빨간 점선
- 막대는 ax.bar 로 한 번 만들고 update 에서 set_height 만
- ani.save('report.gif', writer=PillowWriter(fps=30), dpi=60) 로 저장하고 파일 크기(KB)를 print. FFmpeg 가 있으면 report.mp4 도
- 영상 길이(120/30), 총생산량, 계획량(960)을 print. 그래프 글자는 영어
- 마지막에 "왼쪽 파일 창에서 내려받기" 안내 주석''',
    check=["ani.save 를 plt.show() 나 HTML(…) 보다 먼저 했나요?"],
)

# ───────────── 10 ─────────────
card(
    id="fix", src="10/10", case="all", host="team", pose="factory/doc_P01", motion="S14",
    cmd="ani = … · set_data · return · set_xlim/ylim · to_jshtml()",
    title="네 공장의 화면 고장 다섯 가지, 다 함께 고치기",
    hello="이번엔 다 같이 모였어요. 일 시작 전 안전 회의(TBM)처럼, 고장 신호를 하나씩 짚어 봐요!",
    desc="① 화면이 하얗거나 멈춤 → ani 에 담아 붙잡아요. ② 선이 계속 쌓임 → 배우는 한 번 만들고 set_data 로 고쳐요. "
         "③ 일부만 바뀜 → 바뀐 배우를 모두 return 하거나 blit=False. ④ 축이 흔들림 → 축 범위를 고정해요. "
         "⑤ Colab 에서 한 장면만 보임 → HTML(ani.to_jshtml()) 로 보여 줘요(파일이 커질 수 있어요). 아래 코드는 ② 를 숫자로 확인해요.",
    points=["멈춤 → ani 붙잡기 · 쌓임 → set_data", "안 바뀜 → 전부 return 또는 blit=False", "흔들림 → 범위 고정 · 한 장면 → to_jshtml"],
    words=[["TBM", "Tool Box Meeting. 일 시작 전 짧게 위험을 짚는 공장 회의예요."], ["증상", "겉으로 보이는 고장 모습이에요."]],
    code=HEAD + '''
t = np.linspace(0, 6, 300)

# ② 잘못: 장면마다 ax.plot → 선이 쌓인다
fig, ax = plt.subplots()
for i in range(30):
    ax.plot(t, np.sin(t - 0.1*i), color="#c93030", alpha=.3)
print("bad  : lines in ax =", len(ax.lines))
plt.close(fig)

# 고친 판: 배우 하나 + set_data + 범위 고정 + return + ani 에 담기
fig, ax = plt.subplots(figsize=(6, 3))
line, = ax.plot(t, np.sin(t), color="#0b7a86", lw=2)
ax.set_xlim(0, 6); ax.set_ylim(⟦-1.2⟧, 1.2)                     # ④ 범위 고정
ax.set_title("Vibration sensor (fixed)")
def update(i):
    line.⟦set_data⟧(t, np.sin(t - 0.1*i))                      # ② 고치기
    return ⟦line⟧,                                              # ③ 바뀐 배우 돌려주기
⟦ani⟧ = FuncAnimation(fig, update, frames=63, interval=33, blit=True)   # ① 붙잡기
for i in range(30): update(i)
print("good : lines in ax =", len(ax.lines))
''' + TAIL,
    blanks=["세로축 아래 끝 (−1.2)", "선의 x·y 를 함께 바꾸는 명령", "돌려줄 배우 이름", "붙잡아 둘 변수 이름"],
    lab="fix",
    mission="문제 다섯 개를 하나씩 켜서 증상을 보고, '모두 고치기'를 눌러 다섯 개 다 초록불로 만드세요.",
    talk=[["doc", "doc_judge", "증상 → 원인 → 처방. 오늘 배운 걸 다섯 줄로 정리하면 이거예요."],
          ["sia", "sia_shock", "관제 화면이 하얘요… 뭘 잘못한 거죠?"],
          ["fly", "fly_point", "하얀 화면이면 ani 를 안 잡은 거야. ①번 처방."],
          ["x1", "x1_joy", "(반짝) 축이 춤추면 ④번!"], ["x2", "x2_proud", "(…) 선이 쌓이면 ②번."], ["x3", "x3_joy", "(딸랑) 한 장면만 보이면 ⑤번이에요."],
          ["moa", "moa_cheer", "다섯 개 다 초록불 만들면 오늘 실습 끝이에요!"]],
    prompt_html='''HTML 파일 하나로 "애니메이션 고장 진단 연습판" 을 만들어 줘.
- 흰 배경, 왼쪽에 물결 선 그래프 애니메이션, 오른쪽에 신호등 5개(① 화면 멈춤 ② 선 쌓임 ③ 일부만 갱신 ④ 축 흔들림 ⑤ 한 장면만)
- 문제 스위치 5개: 켜면 그 고장을 흉내 내 줘 (① 그림 멈춤 ② 지난 선을 지우지 않고 쌓기 ③ 선 오른쪽 절반이 회색 점선으로 안 바뀜 ④ 세로축 범위가 장면마다 바뀜 ⑤ "정지 그림 1장" 표시와 함께 멈춤) — 켜진 문제는 신호등 빨강
- [모두 고치기] 버튼, 다섯 개를 모두 한 번씩 켜 봤고 지금 다 꺼져 있으면 "진단 완료!" 메시지
- 외부 라이브러리 없이, 한국어 주석''',
    prompt_py='''Colab 용 matplotlib 코드를 써 줘. 애니메이션 실수 다섯 가지를 보여 주는 교육용이야.
- 먼저 '잘못된' 예: 장면마다 ax.plot 을 30번 불러 선이 몇 개 쌓이는지 print
- 그다음 '고친' 예: 선 하나(line,), 축 범위 고정(set_xlim 0~6, set_ylim -1.2~1.2), update 에서 line.set_data 와 return line,, ani 변수에 담기
- update 를 30번 불러도 선이 1개인지 print
- 각 줄에 ①~⑤ 중 어떤 실수를 막는지 한국어 주석. 마지막 두 줄 plt.close(), HTML(ani.to_jshtml())''',
    check=["잘못된 예는 30개, 고친 예는 1개로 나오나요?"],
)

# ───────────── 11 ─────────────
card(
    id="control", src="종합", case="all", host="team", pose="factory/asst_P09", motion="M14",
    cmd="fig, axs = plt.subplots(2, 2) · update 하나로 네 공장",
    title="종합 실습: 네 공장 관제실 대시보드",
    hello="마지막은 관제실이에요. 네 공장 화면을 한 판에 모아서 함께 움직여 봐요!",
    desc="지금까지 배운 것을 모아 2×2 대시보드를 만들어요. 120분 동안 1분이 한 장면이에요(숫자는 모두 연습용으로 지어낸 값). "
         "왼쪽 위: 스마트팩토리 진동 센서(최근 30분), 오른쪽 위: 시멘트 가마 출구 온도, 왼쪽 아래: 생선 S·M·L 누적 마릿수, 오른쪽 아래: 포장 라인 누적 생산량과 계획선. "
         "진동이 1.0 을 넘으면 경보 글자가 빨갛게 켜져요. update 하나가 네 칸의 배우를 모두 고치고, 축 범위는 처음에 고정해요. 막대와 글자가 많아 blit=False 로 둬요.",
    points=["subplots(2, 2) → 네 칸, 배우는 칸마다 한 번", "update 하나가 선·막대·글자를 모두 고친다", "범위 고정 + blit=False 로 안정적으로"],
    words=[["관제실", "여러 공장 화면을 한곳에서 지켜보는 방이에요."], ["경보 (alarm)", "정해 둔 값을 넘으면 켜지는 알림이에요."], ["누적", "처음부터 지금까지 더한 값이에요."]],
    code=HEAD + '''
rng = np.random.default_rng(11)                       # 연습용으로 지어낸 120분 데이터
M = 120
m = np.arange(M)
vib = 0.5*np.sin(2*np.pi*m/12) + rng.normal(0, 0.15, M)
vib[80:86] += 1.3                                     # 80~85분: 진동이 갑자기 커진다
kiln = 1450 + 15*np.sin(2*np.pi*m/60) + rng.normal(0, 5, M)
fish = np.array([rng.multinomial(5, [.3, .5, .2]) for _ in m]).cumsum(axis=0)   # S, M, L 누적
prod = rng.poisson(10, M).cumsum()                    # 포장 라인 누적 생산량
plan = 10*(m + 1)

fig, axs = plt.subplots(2, 2, figsize=(9, 5.6))
(a1, a2), (a3, a4) = axs
v_line, = a1.plot([], [], color="#0b7a86")
alarm = a1.text(0.02, 0.85, "", transform=a1.transAxes, color="#c93030", fontsize=11)
a1.axhline(1.0, color="#c93030", ls="--", lw=1)
a1.set(xlim=(0, 30), ylim=(-1.5, 2.2), title="Smart factory: vibration (last 30 min)")
k_line, = a2.plot([], [], color="#c2410c")
a2.set(xlim=(0, M), ylim=(1380, 1520), title="Cement: kiln outlet temp (C)")
bars = a3.bar(["S", "M", "L"], [0, 0, 0], color=["#9cc3f5", "#1f6fd6", "#0b3d91"])
a3.set(ylim=(0, fish[-1].max()*1.15), title="Fish sorting: count by grade")
p_line, = a4.plot([], [], color="#7a3fd6", label="actual")
a4.plot(m, plan, "--", color="#c93030", lw=1, label="plan")
a4.set(xlim=(0, M), ylim=(0, max(prod[-1], plan[-1])*1.1), title="Packing line: cumulative units")
a4.legend(loc="upper left", fontsize=8)
fig.tight_layout()

def update(i):
    lo = max(0, i - 29)
    v_line.set_data(m[lo:i+1] - lo, vib[lo:i+1])
    alarm.set_text("ALARM: vibration > 1.0" if vib[i] > 1.0 else "")
    k_line.set_data(m[:i+1], kiln[:i+1])
    for b, h in zip(bars, fish[i]):
        b.set_height(h)
    p_line.set_data(m[:i+1], prod[:i+1])
    return [v_line, alarm, k_line, p_line, *bars]

ani = FuncAnimation(fig, update, frames=⟦M⟧, interval=80, blit=⟦False⟧)
print("alarm minutes:", [int(k) for k in m[vib > 1.0]])
print("kiln min/max:", round(kiln.min()), round(kiln.max()), "C | fish S/M/L:", fish[-1].tolist())
print("units:", prod[-1], "| plan:", plan[-1])
''' + TAIL,
    blanks=["장면 수 = 120분을 담은 변수", "막대·글자가 많을 때 안정적인 blit 값"],
    lab="control", export=["vib", "kiln", "fish", "prod", "plan"],
    mission="재생하다가 진동 경보(ALARM)가 켜진 순간에 '멈춤'을 눌러 잡아 보세요. 그때가 몇 분인지 하루가 읽어 줍니다.",
    talk=[["asst", "asst_report", "경보는 83~85분에 켜져요. 아래 실행 결과의 alarm minutes 와 같아요."],
          ["doc", "doc_magic", "네 칸이어도 원리는 같아요. 무대 한 번, update 하나."],
          ["x3", "x3_joy", "(딸랑) 이 화면도 9번 카드처럼 GIF 로 저장할 수 있어요."]],
    prompt_html='''HTML 파일 하나로 "네 공장 관제실" 대시보드를 만들어 줘. 숫자는 모두 연습용으로 지어내고, 화면에 "연습용 데이터" 라고 적어 줘.
- 흰 배경, 2×2 칸 canvas, 120분을 1분씩 재생(1분 = 장면 하나)
  1) 스마트팩토리 진동 센서: 최근 30분 선, 1.0 에 빨간 점선. 80~85분에 진동이 크게 튀게. 1.0 을 넘으면 칸 테두리가 빨개지고 "경보!" 글자
  2) 시멘트 가마 출구 온도: 1450 ℃ 근처에서 오르내리는 선 (세로 1380~1520)
  3) 생선 분류: S·M·L 누적 마릿수 막대 (1분에 5마리, 비율 3:5:2)
  4) 포장 라인: 누적 생산량 선과 계획(분당 10개) 빨간 점선
- 위쪽에 시각(10:00 시작), 경보 횟수, 계획 대비 % 를 숫자 카드로
- [재생/멈춤], 속도 선택(느리게/보통/빠르게). 외부 라이브러리 없이, 한국어 주석, 중학생 눈높이''',
    prompt_py='''Colab 용 matplotlib 애니메이션 코드를 써 줘. 숫자는 연습용으로 np.random.default_rng(11) 로 만들어 줘.
- 120분, 2×2 subplots: ① 진동 센서(최근 30분 창, 80~85분에 +1.0 튐, 1.0 넘으면 'ALARM' 글자) ② 시멘트 가마 출구 온도(1450 근처) ③ 생선 S·M·L 누적 막대(분당 5마리, 비율 .3/.5/.2) ④ 포장 라인 누적 생산량(poisson 10)과 계획선(분당 10)
- 모든 선·막대·글자는 한 번만 만들고 update(i) 하나에서 set_data / set_height / set_text 로 고쳐 줘
- 축 범위는 처음에 고정, FuncAnimation(frames=120, interval=80, blit=False)
- 경보가 난 분, 가마 온도 최저·최고, 최종 생산량을 print. 마지막 두 줄 plt.close(), HTML(ani.to_jshtml()). 그래프 글자는 영어''',
    check=["네 칸 모두 update 하나 안에서 고치나요?"],
)
