# 움직이는 공장 대시보드

**matplotlib 애니메이션 카드 10장 + 종합 실습 — 네 공장 사례, 연구실 식구 아홉 명이 한 장씩 설명합니다**

사이트: https://adminmrobo.github.io/moving_factory_dashboard/

스마트팩토리 · 시멘트 공정 · 생선 분류 · 스마트 제조, 네 공장의 화면을 움직이게 만들면서 `FuncAnimation` 을 익히는 한 페이지 책입니다. 중학생도 따라 할 수 있게 해요체로 쓰고, 어려운 말은 카드마다 풀어 두었습니다.

## 카드 구성

| # | 원본 | 공장 | 선생님 | 배우는 것 |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 스마트팩토리 | 박사 | 애니메이션 = 조금씩 고쳐 다시 그리기 (진동 센서 · 헤어 플립북) |
| 2 | 02/10 | 🔥 시멘트 공정 | 조수 하루 | Figure · Axes · Line2D (킬른 온도) |
| 3 | 03/10 | 🔥 시멘트 공정 | 초파리 연구원 | update 와 set_ydata (뜨거운 자리 이동) |
| 4 | 04/10 | 📊 스마트 제조 | 주판봇 | FuncAnimation · interval · ani 붙잡기 (포장 라인) |
| 5 | 05/10 | 🤖 스마트팩토리 | 인턴 시아 | fps · 끊김 없는 반복 (로봇 팔 모터) |
| 6 | 06/10 | 🐟 생선 분류 | 인턴 모아 | 점과 꼬리 (생선 선별 라인) |
| 7 | 07/10 | 🐟 생선 분류 | 미공개 X1 | 선과 글자 함께 · blit (등급 저울) |
| 8 | 08/10 | 🔥 시멘트 공정 | 미공개 X2 | 색 지도 · vmin/vmax (가마 열화상) |
| 9 | 09/10 | 📊 스마트 제조 | 미공개 X3 | GIF·MP4 저장 (생산일보) |
| 10 | 10/10 | 🏭 네 공장 | 식구 모두 | 고장 다섯 가지 진단 |
| 11 | 종합 | 🏭 네 공장 | 식구 모두 | 2×2 관제실 대시보드 |

## 카드마다 하는 것
0. **실험대** — 버튼·막대로 먼저 움직여 보고 '해 보기' 과제를 끝내면 초록불
1. **파이썬 빈칸 채우기 (Colab 전용)** — `___①` 자리만 채워 실행. 힌트·답·정답 코드·실제 실행 결과(GIF)
2. **프롬프트로 대시보드** — AI 에 붙여 넣으면 HTML 파일 하나짜리 대시보드가 나오는 프롬프트. 예시 결과는 `dashboards/`
3. **프롬프트로 파이썬 코드** — AI 에게 시각화 코드를 받고 점검표로 확인

## 그림
표지(`img/cover.jpg`)·대체 표지·썸네일과 카드마다 하나씩 붙는 장면 그림 11장(`assets/scenes/card_NN.webp`)은 Genspark 로 만들었습니다. 프롬프트는 [`docs/COVER.md`](docs/COVER.md) 에 있습니다. 장면 그림의 빈 말풍선에 들어가는 대사는 `build/template.html` 의 `SCN` 에서 고칩니다.

## 캐릭터 자료
[초파리 연구실 캐릭터 표정 라이브러리](https://adminmrobo.github.io/fruitfly-lab-expressions/)의 일곱 가지 자료(표정 · 동작 프레임 · 3D 설정 · 헤어 어레인지 · 공장 복장·동작 · 시리즈 장면 · 캐릭터 DB)를 씁니다. 페이지 아래 '연구실 식구 앨범'에서 모아 볼 수 있습니다. 미공개 X1~X3 는 이번 편에서 처음으로 이름 없이 말도 합니다.

## 다시 만들기
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- 카드 내용·코드·프롬프트: `build/cards.py` (코드 속 `⟦답⟧` = 빈칸)
- 실험대 엔진: `build/lab.js` · 페이지 틀: `build/template.html` · 대시보드 예시 틀: `build/template_dash.html`

카드 10장은 @eeanimation 의 「Animation with Matplotlib」 카드 구성을 참고해 공장 사례로 새로 풀어 썼습니다. 공장 숫자는 모두 연습용으로 지어낸 값입니다.

---
글 · 안상선 ((주)M-Robo 대표) · sangsun.ahn@gmail.com · © 2026 All rights reserved.
주판봇은 연구실 캐릭터이며, 극 중 대사는 비유일 뿐 투자 권유가 아닙니다.
