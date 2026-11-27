# 움직이는 공장 대시보드 — Genspark 이미지 프롬프트

저장소: `adminmrobo/moving_factory_dashboard` · 사이트: https://adminmrobo.github.io/moving_factory_dashboard/
`cover_manifest.json`의 `cover` 항목(`img/cover.jpg`, 1600×1067)과 카드 장면 그림(`assets/scenes/card_NN.webp`)의 프롬프트 문서입니다.

## 쓰는 법

1. **공통 스타일**과 **캐릭터 설정**은 매번 프롬프트 앞에 함께 붙여 넣습니다. Genspark는 앞 대화를 잘 이어받지 못하므로 그림마다 따로 넣는 편이 안전합니다.
2. 캐릭터 얼굴이 흔들리면 `assets/chars/*.webp`, `assets/factory/*.webp` 그림을 **참고 이미지로 함께 올립니다** (아래 표의 파일명).
3. 그림 속 글자는 넣지 않습니다(한글이 깨지기 때문). 말풍선은 **빈 말풍선**으로 받고, 글자는 페이지에서 얹습니다.
4. 결과물 비율: 표지 3:2(1600×1067), 장면 16:9(1280×720 이상 → 640×360으로 줄여 webp), 썸네일 1:1.

---

## 1. 공통 스타일 (모든 프롬프트 맨 앞에)

```text
16-bit RPG pixel art, SNES-era JRPG style, crisp pixel edges, limited palette, no anti-aliasing blur,
cute chibi-to-anime proportions, clean bright lighting, mostly white and very light gray background tones,
clean modern factory interior, friendly educational mood.
No text, no letters, no numbers, no logos, no watermark anywhere in the image.
Speech bubbles, if any, must be completely empty white bubbles with black pixel outline.
```

## 2. 캐릭터 설정 (필요한 인물만 골라 붙여 넣기)

공장 장면에서는 아홉 명 모두 **같은 작업복**을 입습니다.

```text
Factory outfit for every character: yellow hard hat, navy-blue work coveralls with silver reflective stripes
on arms and legs, gray work gloves, black safety boots.
```

| 약칭 | 이름 | 영어 묘사 (프롬프트에 그대로) | 참고 그림 |
|---|---|---|---|
| doc | 박사 | middle-aged man, spiky black hair with a white streak, teal rectangular glasses, big confident smile | `chars/doc_front.webp`, `factory/doc_P01.webp` |
| asst | 조수 하루 | young woman, very long pink hair with two round buns on top and a navy-blue streak in the front bangs, big blue eyes | `chars/asst_smile.webp`, `factory/asst_P01.webp` |
| fly | 초파리 연구원 | anthropomorphic fruit fly, large glossy red compound eyes, black body, translucent wings, blue and pink cable-like antennae | `chars/fly_point.webp`, `factory/fly_P01.webp` |
| jupanbot | 주판봇 | small boxy beige robot, retro CRT-monitor face with green pixel eyes and smile, antenna with a ball tip, wooden abacus on its chest, gray tank treads | `chars/robo_smile.webp`, `factory/robo_P01.webp` |
| sia | 인턴 시아 | young woman, long straight black hair, calm gray eyes, gentle smile | `chars/sia_guide.webp`, `factory/sia_P01.webp` |
| moa | 인턴 모아 | young woman, long wavy light-brown hair with a small white ribbon, warm amber eyes, cheerful | `chars/moa_guide.webp`, `factory/moa_P01.webp` |
| x1 | 미공개 X1 | completely black silhouette figure, only white dot eyes and pink cheeks visible, big pink bow on a high ponytail | `chars/x1_smile.webp` |
| x2 | 미공개 X2 | completely black silhouette figure, only white dot eyes and pink cheeks visible, black beret and round teal glasses | `chars/x2_smile.webp` |
| x3 | 미공개 X3 | completely black silhouette figure, only white dot eyes and pink cheeks visible, cat-ear hood with two yellow pom-pom drawstrings | `chars/x3_smile.webp` |

> X1~X3는 **이름을 밝히지 않은 실루엣**이 설정입니다. 얼굴·머리색이 드러나면 다시 생성하세요 (`fully black silhouette, no visible face details except white dot eyes` 를 한 번 더 넣으면 잘 지켜집니다).

---

## 3. 표지 — `img/cover.jpg` (3:2, 1600×1067)

```text
[공통 스타일]
[캐릭터 설정: doc, asst, fly, jupanbot, sia, moa, x1, x2, x3 + factory outfit]

Wide 3:2 cover illustration. A bright, clean factory control room seen from a slightly high angle.
Center back: a large wall of four monitors arranged 2x2, each showing a simple glowing chart —
a green sine-wave line, an orange temperature curve, a dotted trail of moving points, and a small blue-to-red heat-map.
Through big windows behind the monitors, four factory zones are visible side by side:
a robot arm assembly cell, a long rotating cement kiln, a fish sorting conveyor belt, and a box packaging line.
Foreground: all nine characters in factory outfits gathered around a control desk.
The doctor stands in the middle pointing at the monitor wall; Haru holds a tablet;
Jupanbot rolls forward with its abacus; the fruit fly researcher checks a gauge;
interns Sia and Moa wave at the viewer; X1, X2, X3 peek in from the right side as black silhouettes.
Small motion lines on the conveyor and robot arm to show that everything is moving.
Leave the top 20% of the image calm and light for a title overlay.
```

### 3-1. 대체 표지 (인물 적게, 기계 중심)

```text
[공통 스타일]
[캐릭터 설정: asst, sia, moa + factory outfit]

Wide 3:2 illustration. A long white factory hall with a conveyor belt running diagonally from bottom-left to upper-right.
Along the belt: a robot arm, a small kiln with an orange glow, a tray of silver fish, and stacked cardboard boxes.
Above the belt hangs one big monitor showing a bright green wave line with small arrows indicating it is animating.
Haru stands in the foreground with a clipboard, Sia and Moa beside her looking up at the monitor in wonder.
Plenty of empty light space in the upper-left for a title overlay.
```

### 3-2. 썸네일 (1:1)

```text
[공통 스타일]
[캐릭터 설정: jupanbot + factory outfit]

Square 1:1 icon-like illustration on a pure white background.
Jupanbot in a yellow hard hat holds up a small monitor that shows a glowing green sine wave with motion lines.
Around it float four tiny pixel icons: a robot arm, a cement kiln, a fish, a cardboard box.
Simple, centered, readable at small size.
```

---

## 4. 카드 장면 그림 11장 (16:9)

파일명 제안: `assets/scenes/card_01.webp` ~ `card_11.webp`. 모든 프롬프트 앞에 **[공통 스타일] + 해당 인물 설정 + factory outfit**을 붙입니다.

**1 · 애니메이션 = 조금씩 고쳐 다시 그리기 (박사)**
```text
16:9 scene. Smart factory floor with a conveyor belt. The doctor holds up a small flip-book;
its pages fan out showing the same wave line shifted slightly on each page.
Behind him a monitor shows the same green wave line. Interns Sia and Moa watch, amazed. One empty speech bubble near the doctor.
```

**2 · Figure · Axes · Line2D (조수 하루)**
```text
16:9 scene. Cement plant with a long rotating kiln glowing orange in the background.
Haru stands in front of a large white board that shows three nested frames: an outer frame, an inner chart area, and one orange line inside —
like a stage, a stage floor, and an actor. She gestures to each layer. One empty speech bubble.
```

**3 · update와 set_ydata (초파리 연구원)**
```text
16:9 scene. Beside the cement kiln, a monitor shows a temperature curve with a bright orange hot spot that has moved to a new position,
a faint ghost of its previous position left behind. The fruit fly researcher points at the moving hot spot with one hand
and turns a small dial with the other. One empty speech bubble.
```

> **3번 다시 만들기 (2026-11-27)** — 첫 결과가 표지 구도(아홉 명 단체 사진)를 그대로 따라 나왔습니다. 표지 그림을 참고 이미지로 올리지 말고, 아래를 덧붙여 다시 생성하세요.
> ```text
> ONLY ONE character in this image: the fruit fly researcher. No other people, no robot, no silhouettes.
> Do not reuse the composition of any previous group picture. Close-up, the researcher fills the left 40% of the frame,
> a large monitor fills the right side with the temperature curve and the moving orange hot spot clearly visible.
> One empty speech bubble at the top-left, at least 20% of the image width.
> ```

**4 · FuncAnimation · interval · ani 붙잡기 (주판봇)**
```text
16:9 scene. Packaging line with cardboard boxes moving on rollers. Jupanbot holds a big pixel stopwatch in one arm
and firmly grips a glowing rope that connects to the monitor, as if holding on so the animation does not run away.
The monitor shows boxes as small squares moving along a line. One empty speech bubble.
```

**5 · fps · 끊김 없는 반복 (인턴 시아)**
```text
16:9 scene. Smart factory robot cell. A robot arm rotates in a full circle, with a dotted circular motion trail.
Next to it a monitor shows a smooth wave that loops back to its start without a break.
Sia points at the loop with a calm confident smile. One empty speech bubble.
```

**6 · 점과 꼬리 (인턴 모아)**
```text
16:9 scene. Fish sorting conveyor with silver fish. Above the belt, a monitor shows one bright dot
followed by a fading trail of smaller dots, tracing the fish's path.
Moa, cheerful, follows the dot with her finger. One empty speech bubble.
```

**7 · 선과 글자 함께 · blit (미공개 X1)**
```text
16:9 scene. Fish grading scale area: a fish lies on a digital scale, a monitor shows a weight line graph
and a big blank grade badge next to it (no letters). X1, a fully black silhouette with a pink bow ponytail and white dot eyes,
stands on a small step stool pointing at both the graph and the badge. One empty speech bubble.
```

**8 · 색 지도 · vmin/vmax (미공개 X2)**
```text
16:9 scene. Cement kiln seen through a thermal camera: a monitor shows a heat-map from blue to yellow to red
with a vertical color bar beside it. X2, a fully black silhouette with a black beret and round teal glasses,
adjusts two slider knobs at the bottom and top of the color bar. One empty speech bubble.
```

**9 · GIF·MP4 저장 (미공개 X3)**
```text
16:9 scene. Office corner of the smart manufacturing plant. X3, a fully black silhouette with a cat-ear hood and yellow pom-pom drawstrings,
holds up a film reel in one hand and a small floppy-disk-like save icon in the other.
A printer beside it outputs a daily production report with tiny chart thumbnails (no text). One empty speech bubble.
```

**10 · 고장 다섯 가지 진단 (식구 모두)**
```text
16:9 scene. Factory maintenance bay. Five small monitors in a row, each showing a broken chart:
a frozen line, a blank screen, a flickering line, a chart squeezed off-screen, a line overlapping itself.
The doctor holds a stethoscope to one monitor, Haru takes notes, Jupanbot calculates on its abacus,
the fruit fly researcher inspects with a magnifying glass, Sia and Moa carry toolboxes,
X1, X2, X3 peek from behind a crate as silhouettes. Light, humorous mood. No speech bubbles.
```

**11 · 2×2 관제실 대시보드 (종합, 식구 모두)**
```text
16:9 scene. Night shift in a clean control room, room lights soft but monitors bright.
A big 2x2 monitor wall: green vibration wave, orange kiln temperature curve, fish dot with trail, heat-map.
All nine characters sit or stand in a row with their backs half-turned to the viewer, looking up at the wall,
one hand raised in a small celebration. Calm, satisfying ending mood. No speech bubbles.
```

---

## 5. 다시 생성할 때 점검표

- [ ] 픽셀아트(16비트 RPG)로 나왔는가 — 매끈한 일러스트·3D 렌더면 다시
- [ ] 배경이 밝은 흰색·연회색 위주인가
- [ ] 그림 속에 글자·숫자·로고가 없는가 (말풍선은 비어 있는가)
- [ ] 하루의 앞머리 남색 줄, 박사의 흰 머리 줄, 주판봇의 주판이 살아 있는가
- [ ] X1~X3가 끝까지 검은 실루엣인가
- [ ] 공장 장면이면 아홉 명 모두 노란 안전모·남색 작업복인가

---

## 부록 · 이전 표지 프롬프트 (보관)

2026-11-27 이전 판입니다. 지금 표지(`img/cover.jpg`)는 위 3장 프롬프트로 만들었습니다.

### 표지 그림 프롬프트 (Genspark, 3:2)

낮의 연구실 → 공장 관제실. 흰 배경 톤, 네 공장이 창 너머로 보인다.

```
detailed 16-bit SNES-era pixel art, wide 3:2 hero illustration, bright daytime factory control room with a big window and natural sunlight, white walls,
a large wall of four monitors showing moving charts as simple shapes only: a teal wave line, an orange-red temperature hill, blue size bars, a purple rising line (no text, no numbers),
through the window: a small conveyor robot cell, a long rotating cement kiln with gentle heat haze, a fish sorting belt with three bins, a packing line with boxes,
front row: calm girl maid intern with long straight jet-black hair and side-swept bangs, no headdress, charcoal-black maid dress with large gray bow and long white frilled apron, pressing a play button on a laptop;
gentle girl maid intern with long ash-beige wavy hair, white frilled maid headband with a ribbon over the left ear, red and navy plaid bow tie, camel cardigan, white frilled apron, cheering;
middle: chibi scientist with thin teal rectangular glasses, spiky black hair with one white streak, white lab coat over black vest and tie, pointing at the monitors;
girl researcher with long pink hair in two round buns with a navy streak, white lab coat over lavender hoodie, holding an infrared thermometer;
anthropomorphic fruit fly researcher with big red compound eyes and a blue helmet with a gold stripe, holding a wrench;
JUPANBOT, boxy beige retro CRT-monitor robot with a dark green screen face in mint pixel blocks, short antenna with one red-brown abacus bead, tank treads, holding a small wooden abacus;
back row: three cute solid dark navy-black silhouettes with thin purple rim light and white dot eyes, one with a pink ribbon, one with teal glasses glint, one small with a yellow bell,
everyone wearing white safety helmets except the silhouettes, cheerful, clean composition, no text, no letters, no numbers, no logos
```

네거티브: `text, letters, numbers, watermark, logo, night, dark room, neon, realistic photo, 3D render, white round robot head, yellow eyes, floating robot, gold coins, fire accident, injury`
