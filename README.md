**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 움직이는 공장 대시보드

**matplotlib 애니메이션 카드 10장 + 종합 실습 — 네 공장 사례, 연구실 식구 아홉 명이 한 장씩 설명합니다**

사이트: https://adminmrobo.github.io/moving_factory_dashboard/

스마트팩토리 · 시멘트 공정 · 생선 분류 · 스마트 제조, 네 공장의 화면을 움직이게 만들면서 `FuncAnimation` 을 익히는 한 페이지 책입니다. 중학생도 따라 할 수 있게 해요체로 쓰고, 어려운 말은 카드마다 풀어 두었습니다.

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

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

---

<a id="en"></a>

# The Moving Factory Dashboard

**matplotlib animation cards 10 + capstone exercise — your factory case, nine lab members each explain one card**

Site: https://adminmrobo.github.io/moving_factory_dashboard/index.en.html

This is a one-page book that teaches `FuncAnimation` by making the screens of four factories move: a smart factory, a cement process, fish sorting, and smart manufacturing. It is written in a friendly tone so middle schoolers can follow, and hard words are explained on every card.

## Language

This series can be read in the Korean original and six foreign-language editions.

- How to choose: pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: on your first visit to the Korean page, if your browser language is supported, it moves you to that language edition. If you enter through a translated address, it opens as is.
- Add `?lang=en` (or similar) at the end of the address to open that language directly.
- Language edition files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Card structure

| # | Original | Factory | Teacher | What you learn |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Smart factory | Doctor | Animation = redrawing with small changes (vibration sensor · hair flipbook) |
| 2 | 02/10 | 🔥 Cement process | Assistant Haru | Figure · Axes · Line2D (kiln temperature) |
| 3 | 03/10 | 🔥 Cement process | Fruit Fly Researcher | update and set_ydata (moving the hot spot) |
| 4 | 04/10 | 📊 Smart manufacturing | AbaBot | FuncAnimation · interval · holding ani (packing line) |
| 5 | 05/10 | 🤖 Smart factory | Intern Sia | fps · seamless repetition (robot arm motor) |
| 6 | 06/10 | 🐟 Fish sorting | Intern Moa | Dot and tail (fish sorting line) |
| 7 | 07/10 | 🐟 Fish sorting | Secret X1 | Lines and letters together · blit (grade scale) |
| 8 | 08/10 | 🔥 Cement process | Secret X2 | Color map · vmin/vmax (kiln thermal image) |
| 9 | 09/10 | 📊 Smart manufacturing | Secret X3 | GIF·MP4 saving (production report) |
| 10 | 10/10 | 🏭 Four factories | All members | Diagnosing five faults |
| 11 | Final | 🏭 Four factories | All members | 2×2 control room dashboard |

## What each card does
0. **Lab bench** — move the buttons and bars first; finish the 'Try it' task and get a green light
1. **Fill in the Python blanks (Colab only)** — fill only the `___①` spots and run. Hints · answers · answer code · actual run result (GIF)
2. **Dashboard with a prompt** — a prompt that, pasted into an AI, produces a single-HTML-file dashboard. Example results are in `dashboards/`
3. **Python code with a prompt** — get visualization code from an AI and check it with a checklist

## Figure
The cover (`img/cover.jpg`), the alternate cover, the thumbnail, and the 11 scene pictures (`assets/scenes/card_NN.webp`), one per card, were made with Genspark. The prompts are in [`docs/COVER.md`](docs/COVER.md). The lines in the scene pictures' empty speech bubbles are edited in `SCN` in `build/template.html`.

## Character material
Uses seven kinds of material from the [Fruit Fly Lab character expression library](https://adminmrobo.github.io/fruitfly-lab-expressions/) (expressions · action frames · 3D settings · hair arrangements · factory outfits and actions · series scenes · character DB). You can see them together in the 'Lab member album' at the bottom of the page. Secret X1~X3 speak for the first time in this episode, still without names.

## How to rebuild
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Card content, code, prompts: `build/cards.py` (`⟦answer⟧` in the code = blank)
- Lab bench engine: `build/lab.js` · page template: `build/template.html` · dashboard example template: `build/template_dash.html`

The 10 cards are newly written with factory cases, referring to the card structure of @eeanimation's "Animation with Matplotlib". All factory numbers are made-up values for practice.

---
Written by Ahn Sang-Sun (CEO, M-Robo Inc.) · sangsun.ahn@gmail.com · © 2026 All rights reserved.
AbaBot is a lab character, and its lines in the story are metaphors only, not investment advice.

---

<a id="zh"></a>

# 动态工厂仪表盘

**matplotlib 动画卡片 10 张 + 综合实习 —— 以四家工厂为例，研究室九位成员各讲一张**

网站：https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html

这是一本单页的小书，让智能工厂、水泥工艺、鱼类分拣、智能制造四家工厂的画面动起来，并借此学习 `FuncAnimation`。为了连初中生也能跟着读，采用亲切的口语体，难词在每张卡片里都有解释。

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，如果浏览器语言是支持的语言，就会切换到对应语言版本。通过译文地址进入时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接打开 |
|---|---|---|
| 한국어 | `index.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## 卡片结构

| # | 原版 | 工厂 | 讲解人 | 学习内容 |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 智能工厂 | 博士 | 动画 = 慢慢修改后重画（振动传感器 · 发型翻页） |
| 2 | 02/10 | 🔥 水泥工艺 | 助手小夏 | Figure · Axes · Line2D（窑炉温度） |
| 3 | 03/10 | 🔥 水泥工艺 | 果蝇研究员 | update 与 set_ydata（热点移动） |
| 4 | 04/10 | 📊 智能制造 | 算盘宝 | FuncAnimation · interval · 接住 ani（包装线） |
| 5 | 05/10 | 🤖 智能工厂 | 实习生西娅 | fps · 无缝循环（机器人手臂电机） |
| 6 | 06/10 | 🐟 鱼类分拣 | 实习生茉雅 | 点与尾巴（鱼类分拣线） |
| 7 | 07/10 | 🐟 鱼类分拣 | 未公开 X1 | 线条与文字一起 · blit（等级秤） |
| 8 | 08/10 | 🔥 水泥工艺 | 未公开 X2 | 色图 · vmin/vmax（窑炉热成像） |
| 9 | 09/10 | 📊 智能制造 | 未公开 X3 | GIF·MP4 保存（生产日报） |
| 10 | 10/10 | 🏭 四家工厂 | 全体成员 | 五种故障诊断 |
| 11 | 综合 | 🏭 四家工厂 | 全体成员 | 2×2 中控室仪表盘 |

## 每张卡片做什么
0. **实验台** —— 先用按钮和滑杆动一动，完成'动手试试'任务即可变绿灯
1. **Python 填空（仅限 Colab）** —— 只填 `___①` 处并运行。提供提示、答案、参考代码和实际运行结果（GIF）
2. **用提示词做仪表盘** —— 粘贴到 AI 即可得到一个 HTML 文件的仪表盘提示词。示例结果在 `dashboards/`
3. **用提示词写 Python 代码** —— 请 AI 写可视化代码，并用检查表核对

## 图
封面（`img/cover.jpg`）、替代封面、缩略图，以及每张卡片各一张的场景图 11 张（`assets/scenes/card_NN.webp`）都是用 Genspark 制作的。提示词见 [`docs/COVER.md`](docs/COVER.md)。场景图空白对话框里的台词，在 `build/template.html` 的 `SCN` 中修改。

## 角色资料
使用了[果蝇实验室角色表情库](https://adminmrobo.github.io/fruitfly-lab-expressions/)的七类资料（表情 · 动作帧 · 3D 设定 · 发型造型 · 工厂服装与动作 · 系列场景 · 角色数据库）。可在页面底部的'研究室成员相册'中查看。未公开 X1~X3 在本篇中首次不记名地开口说话。

## 重新生成
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- 卡片内容、代码、提示词：`build/cards.py`（代码中的 `⟦答⟧` = 填空处）
- 实验台引擎：`build/lab.js` · 页面模板：`build/template.html` · 仪表盘示例模板：`build/template_dash.html`

10 张卡片参考了 @eeanimation 的「Animation with Matplotlib」卡片结构，并以工厂案例重新撰写。工厂数字均为练习用虚构值。

---
文字 · 安尚善（(株)M-Robo 代表）· sangsun.ahn@gmail.com · © 2026 All rights reserved.
算盘宝是研究室角色，剧中台词只是比喻，不构成投资建议。

---

<a id="ja"></a>

# 動く工場ダッシュボード

**matplotlib アニメーションのカード10枚＋総合実習 — 4つの工場の事例、研究室の仲間9人が1枚ずつ説明します**

サイト: https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html

スマートファクトリー・セメント工程・魚選別・スマート製造、4つの工場の画面を動かしながら `FuncAnimation` を学ぶ1ページの本です。中学生でもついてこられるように「です・ます調」で書き、難しい言葉はカードごとに解説しています。

## 言語

このシリーズは、韓国語の原本と外国語版6種で読めます。

- 選び方：画面上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて来たとき、ブラウザの言語が対応言語であれば、その言語版に移ります。翻訳版のアドレスから入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版ファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## カードの構成

| # | 原本 | 工場 | 先生 | 学ぶこと |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 スマートファクトリー | 博士 | アニメーション＝少しずつ描き直すこと（振動センサー・ヘアのパラパラ漫画） |
| 2 | 02/10 | 🔥 セメント工程 | 助手ハル | Figure・Axes・Line2D（キルンの温度） |
| 3 | 03/10 | 🔥 セメント工程 | ショウジョウバエ研究員 | update と set_ydata（熱い場所の移動） |
| 4 | 04/10 | 📊 スマート製造 | 球算ボット | FuncAnimation・interval・ani を掴む（梱包ライン） |
| 5 | 05/10 | 🤖 スマートファクトリー | インターンのシア | fps・途切れない繰り返し（ロボットアームのモーター） |
| 6 | 06/10 | 🐟 魚選別 | インターンのモア | 点としっぽ（魚の選別ライン） |
| 7 | 07/10 | 🐟 魚選別 | 未公開X1 | 線と文字をいっしょに・blit（等級の秤） |
| 8 | 08/10 | 🔥 セメント工程 | 未公開X2 | 色の地図・vmin/vmax（かまの熱画像） |
| 9 | 09/10 | 📊 スマート製造 | 未公開X3 | GIF・MP4 保存（生産日報） |
| 10 | 10/10 | 🏭 4つの工場 | 仲間全員 | 故障5種の診断 |
| 11 | 総合 | 🏭 4つの工場 | 仲間全員 | 2×2 管制室ダッシュボード |

## カードごとにやること
0. **実験台** — ボタンやバーで先に動かしてみて、「やってみよう」の課題をクリアすると青信号
1. **Pythonの穴埋め（Colab 専用）** — `___①` の場所だけ埋めて実行。ヒント・答え・正解コード・実際の実行結果（GIF）
2. **プロンプトでダッシュボード** — AIに貼り付けると HTML ファイル1つのダッシュボードが出てくるプロンプト。例の結果は `dashboards/` に
3. **プロンプトでPythonコード** — AIに可視化コードをもらい、チェック表で確認

## 図
表紙（`img/cover.jpg`）・代替の表紙・サムネイルと、カードごとに1枚ずつ付く場面絵11枚（`assets/scenes/card_NN.webp`）は Genspark で作りました。プロンプトは [`docs/COVER.md`](docs/COVER.md) にあります。場面絵の空の吹き出しに入るセリフは `build/template.html` の `SCN` で直します。

## キャラクター資料
[ショウジョウバエ研究室のキャラクター表情ライブラリ](https://adminmrobo.github.io/fruitfly-lab-expressions/)の7種類の資料（表情・動作フレーム・3D設定・ヘアアレンジ・工場の服装と動作・シリーズの場面絵・キャラクターDB）を使っています。ページ下の「研究室の仲間のアルバム」で見られます。未公開X1〜X3 は今回初めて名前のないまま話します。

## 作り直し方
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- カードの内容・コード・プロンプト：`build/cards.py`（コード中の `⟦答⟧` ＝ 空欄）
- 実験台のエンジン：`build/lab.js` · ページの枠：`build/template.html` · ダッシュボード例の枠：`build/template_dash.html`

カード10枚は @eeanimation の「Animation with Matplotlib」のカード構成を参考に、工場の事例で新たに書き直しました。工場の数字はすべて練習用に作った値です。

---
文・安相善（(株)M-Robo 代表）· sangsun.ahn@gmail.com · © 2026 All rights reserved.
球算ボットは研究室のキャラクターで、劇中のセリフは比喩であり、投資の勧誘ではありません。

---

<a id="uz"></a>

# Harakatlanuvchi zavod boshqaruv paneli

**matplotlib animatsiyasi bo‘yicha 10 karta + yakuniy mashq — to‘rt zavod misolida, tadqiqot xonasining to‘qqiz a’zosi har birini tushuntiradi**

Sayt: https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html

Aqlli fabrika, sement jarayoni, baliq saralash va aqlli ishlab chiqarish — to‘rt zavodning ekranini harakatlantirib, `FuncAnimation` ni o‘rganadigan bir sahifalik kitob. O‘rta maktab o‘quvchisi ham qila olsin deb, «-ing» shaklida yozilgan; qiyin so‘zlar har kartada izohlangan.

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilidagi nusxada o‘qish mumkin.

- Tanlash: sahifa yuqorisidagi menyudagi 🌐 til tanlovi yoki o‘ng pastdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreys sahifasiga birinchi kirganda, brauzer tili qo‘llab-quvvatlansa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili orqali kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.til-kodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Karta tuzilmasi

| # | Asl karta | Zavod | O‘qituvchi | Nimani o‘rganasiz |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Aqlli fabrika | Doktor | Animatsiya = asta-sekin qayta chizish (tebranish sensori · soch flipbuki) |
| 2 | 02/10 | 🔥 Sement jarayoni | Yordamchi Haru | Figure · Axes · Line2D (pech harorati) |
| 3 | 03/10 | 🔥 Sement jarayoni | Meva pashshasi tadqiqotchisi | update va set_ydata (issiq joyning siljishi) |
| 4 | 04/10 | 📊 Aqlli ishlab chiqarish | AbaBot | FuncAnimation · interval · ani ni ushlab turish (o‘rash liniyasi) |
| 5 | 05/10 | 🤖 Aqlli fabrika | Stajyor Sia | fps · uzluksiz takror (robot qo‘l motori) |
| 6 | 06/10 | 🐟 Baliq saralash | Stajyor Moa | Nuqta va dum (baliq saralash liniyasi) |
| 7 | 07/10 | 🐟 Baliq saralash | Noma’lum X1 | Chiziq va matn birga · blit (daraja tarozisi) |
| 8 | 08/10 | 🔥 Sement jarayoni | Noma’lum X2 | Rang xaritasi · vmin/vmax (pech issiqlik rasmi) |
| 9 | 09/10 | 📊 Aqlli ishlab chiqarish | Noma’lum X3 | GIF·MP4 saqlash (ishlab chiqarish hisoboti) |
| 10 | 10/10 | 🏭 To‘rt zavod | Tadqiqot xonasining hammasi | Besh nosozlikni tashxislash |
| 11 | Yakuniy | 🏭 To‘rt zavod | Tadqiqot xonasining hammasi | 2×2 nazorat xonasi paneli |

## Har kartada nima qilinadi
0. **Tajriba stoli** — tugma va tayoqcha bilan avval harakatlantirib ko‘ring; 'Sinab ko‘ring' vazifasini bajarsangiz yashil chiroq yonadi
1. **Python bo‘sh joylarni to‘ldirish (faqat Colab)** — faqat `___①` joylarni to‘ldirib ijro eting. Maslahat, javob, javob kodi va haqiqiy ijro natijasi (GIF)
2. **So‘rov bilan boshqaruv paneli** — AI ga joylasangiz, bitta HTML faylli boshqaruv paneli chiqadigan so‘rov. Namunaviy natija `dashboards/` da
3. **So‘rov bilan Python kodi** — AI dan vizualizatsiya kodini oling va tekshiruv ro‘yxati bilan tekshiring

## Rasm
Muqova (`img/cover.jpg`), zaxira muqova va kichik rasmlar hamda har kartaga bittadan qo‘yilgan 11 ta sahna rasmi (`assets/scenes/card_NN.webp`) Genspark yordamida yaratilgan. So‘rovlar [`docs/COVER.md`](docs/COVER.md) da. Sahna rasmidagi bo‘sh nutq pufakchasidagi matn `build/template.html` dagi `SCN` da tahrirlanadi.

## Personaj materiallari
[Meva pashshasi tadqiqot xonasi personaj ifodalari kutubxonasi](https://adminmrobo.github.io/fruitfly-lab-expressions/) dan yetti tur material (ifoda · harakat kadrlari · 3D sozlama · soch turmagi · zavod kiyimi va harakati · seriya sahnasi · personaj ma’lumotlar bazasi) ishlatiladi. Sahifa pastidagi 'Tadqiqot xonasi albomi' da ko‘rish mumkin. Noma’lum X1~X3 bu qismda ilk bor nomsiz gapiradi.

## Qayta yaratish
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Karta matni, kod va so‘rovlar: `build/cards.py` (kodda `⟦javob⟧` = bo‘sh joy)
- Tajriba stoli dvigateli: `build/lab.js` · sahifa shabloni: `build/template.html` · boshqaruv paneli namunasi shabloni: `build/template_dash.html`

10 karta @eeanimation ning «Animation with Matplotlib» karta tuzilmasidan ilhomlanib, zavod misolida yangidan yozilgan. Zavod raqamlari hammasi mashq uchun o‘ylab topilgan.

---
Muallif — Ahn Sang-Sun (M-Robo kompaniyasi rahbari) · sangsun.ahn@gmail.com · © 2026 Barcha huquqlar himoyalangan.
AbaBot — tadqiqot xonasi personaji; sahnadagi gaplar faqat o‘xshatish, investitsiya tavsiyasi emas.

---

<a id="ru"></a>

# Движущаяся фабрика

**Анимация matplotlib: 10 карточек + итоговая работа — примеры четырёх фабрик, девять членов лаборатории объясняют по одной карточке**

Сайт: https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html

Это книжка на одной странице, в которой вы оживляете экраны четырёх фабрик — умной фабрики, цементного процесса, сортировки рыбы и умного производства — и учитесь `FuncAnimation`. Написано просто, с обращением на «ты», трудные слова объяснены в каждой карточке.

## Язык

Серия доступна на корейском оригинале и на шести переводах.

- Как выбрать: в меню вверху страницы — окошко 🌐 Язык, или значок 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, откроется перевод на этом языке. Если вы зашли по адресу перевода — откроется он же.
- Можно добавить `?lang=en` к адресу, чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Состав карточек

| # | Оригинал | Фабрика | Учитель | Чему учимся |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Умная фабрика | Доктор | Анимация = немного менять картинку и перерисовывать (датчик вибрации · перелистыватель причёски) |
| 2 | 02/10 | 🔥 Цементный процесс | Ассистент Хару | Figure · Axes · Line2D (температура печи) |
| 3 | 03/10 | 🔥 Цементный процесс | Исследователь-дрозофила | update и set_ydata (перемещение горячего места) |
| 4 | 04/10 | 📊 Умное производство | АбаБот | FuncAnimation · interval · удержание ani (линия упаковки) |
| 5 | 05/10 | 🤖 Умная фабрика | Стажёрка Сия | fps · бесшовный повтор (мотор роботизированной руки) |
| 6 | 06/10 | 🐟 Сортировка рыбы | Стажёрка Моа | Точка и хвост (линия сортировки рыбы) |
| 7 | 07/10 | 🐟 Сортировка рыбы | Секрет X1 | Линии и буквы вместе · blit (весы сортировки) |
| 8 | 08/10 | 🔥 Цементный процесс | Секрет X2 | Цветовые карты · vmin/vmax (тепловизор печи) |
| 9 | 09/10 | 📊 Умное производство | Секрет X3 | Сохранение в GIF·MP4 (суточный отчёт) |
| 10 | 10/10 | 🏭 Четыре фабрики | все члены лаборатории | Диагностика пяти ошибок |
| 11 | Итог | 🏭 Четыре фабрики | все члены лаборатории | Дашборд диспетчерской 2×2 |

## Что делаем в каждой карточке
0. **Стенд** — сначала двигаете кнопки и ползунки, выполнив задание «Попробуйте», загорается зелёный огонёк
1. **Заполнить пропуски в Python (только Colab)** — заполните `___①` и запустите. Подсказки, ответ, правильный код и результат реального запуска (GIF)
2. **Дашборд по промпту** — промпт, который при вставке в ИИ даёт дашборд из одного HTML-файла. Пример результата — в `dashboards/`
3. **Python-код по промпту** — получите код визуализации от ИИ и проверьте по чек-листу

## Рисунок
Обложка (`img/cover.jpg`), запасная обложка и миниатюры, а также 11 сюжетных картинок (по одной на карточку, `assets/scenes/card_NN.webp`) сделаны в Genspark. Промпты — в [`docs/COVER.md`](docs/COVER.md). Текст в пустых облачках сюжетных картинок правится в `SCN` в `build/template.html`.

## Материалы персонажей
Используются семь материалов из [библиотеки выражений персонажей лаборатории дрозофил](https://adminmrobo.github.io/fruitfly-lab-expressions/) (выражения · кадры движения · 3D-настройка · причёски · костюмы и позы · сюжетные сцены · база персонажей). Их можно просмотреть в «Альбоме членов лаборатории» внизу страницы. Секреты X1–X3 в этом выпуске впервые говорят, хотя без имён.

## Как пересобрать
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Содержание карточек, код, промпты: `build/cards.py` (в коде `⟦ответ⟧` = пропуск)
- Движок стенда: `build/lab.js` · шаблон страницы: `build/template.html` · шаблон примера дашборда: `build/template_dash.html`

10 карточек написаны заново на примерах фабрик по структуре «Animation with Matplotlib» @eeanimation. Цифры фабрик придуманы для тренировки.

---
Автор · Ан Сансун (генеральный директор M-Robo) · sangsun.ahn@gmail.com · © 2026 All rights reserved.
АбаБот — персонаж лаборатории, его реплики в сюжете — метафора, а не инвестиционная рекомендация.

---

<a id="vi"></a>

# Bảng điều khiển nhà máy chuyển động

**Thẻ hoạt ảnh matplotlib 10 tấm + bài tập tổng hợp — qua bốn nhà máy, chín thành viên nhóm nghiên cứu giải thích từng thẻ**

Trang web: https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html

Đây là một trang sách giúp bạn làm cho màn hình nhà máy chuyển động và học `FuncAnimation` qua bốn nhà máy: nhà máy thông minh, công đoạn xi măng, phân loại cá, sản xuất thông minh. Viết theo giọng thân thiện để học sinh cấp hai cũng làm theo được, và các từ khó được giải thích trong từng thẻ.

## Ngôn ngữ

Bộ sách này có bản tiếng Hàn gốc và sáu bản dịch ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc thẻ

| # | Thẻ gốc | Nhà máy | Giáo viên | Học gì |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Nhà máy thông minh | Tiến sĩ | Hoạt ảnh = vẽ lại từng chút một (cảm biến rung · flipbook tóc) |
| 2 | 02/10 | 🔥 Công đoạn xi măng | Trợ lý Haru | Figure · Axes · Line2D (nhiệt độ lò nung) |
| 3 | 03/10 | 🔥 Công đoạn xi măng | Nhà nghiên cứu Ruồi giấm | update và set_ydata (di chuyển vị trí nóng) |
| 4 | 04/10 | 📊 Sản xuất thông minh | AbaBot | FuncAnimation · interval · giữ ani (dây chuyền đóng gói) |
| 5 | 05/10 | 🤖 Nhà máy thông minh | Thực tập sinh Sia | fps · lặp liền mạch (motor cánh tay robot) |
| 6 | 06/10 | 🐟 Phân loại cá | Thực tập sinh Moa | Điểm và đuôi (dây chuyền phân loại cá) |
| 7 | 07/10 | 🐟 Phân loại cá | Bí mật X1 | Đường và chữ cùng nhau · blit (cân phân hạng) |
| 8 | 08/10 | 🔥 Công đoạn xi măng | Bí mật X2 | Bản đồ màu · vmin/vmax (nhiệt lò nung) |
| 9 | 09/10 | 📊 Sản xuất thông minh | Bí mật X3 | Lưu GIF·MP4 (nhật ký sản xuất) |
| 10 | 10/10 | 🏭 Bốn nhà máy | Toàn bộ nhóm nghiên cứu | Chẩn đoán năm lỗi |
| 11 | Tổng hợp | 🏭 Bốn nhà máy | Toàn bộ nhóm nghiên cứu | Bảng điều khiển phòng giám sát 2×2 |

## Việc làm trong từng thẻ
0. **Bàn thí nghiệm** — thử di chuyển bằng nút và thanh trước; hoàn thành bài 'Thử làm' thì đèn xanh
1. **Điền chỗ trống Python (chỉ dùng Colab)** — chỉ điền vào chỗ `___①` rồi chạy. Có gợi ý, đáp án, code đáp án và kết quả chạy thực tế (GIF)
2. **Bảng điều khiển bằng prompt** — prompt để dán vào AI và nhận về bảng điều khiển là một tệp HTML. Kết quả ví dụ ở `dashboards/`
3. **Code Python bằng prompt** — nhận code trực quan hóa từ AI và kiểm tra bằng bảng kiểm

## Hình
Ảnh bìa (`img/cover.jpg`), ảnh bìa thay thế, ảnh thu nhỏ và 11 ảnh cảnh (`assets/scenes/card_NN.webp`), mỗi thẻ một tấm, được làm bằng Genspark. Prompt nằm trong [`docs/COVER.md`](docs/COVER.md). Lời thoại điền vào bong bóng trống của ảnh cảnh được chỉnh trong `SCN` của `build/template.html`.

## Tài liệu nhân vật
Sử dụng bảy loại tài liệu từ [Thư viện biểu cảm nhân vật phòng thí nghiệm ruồi giấm](https://adminmrobo.github.io/fruitfly-lab-expressions/) (biểu cảm · khung động tác · thiết lập 3D · kiểu tóc · trang phục nhà máy và động tác · tranh cảnh loạt phim · DB nhân vật). Có thể xem ở phần 'Album thành viên nhóm nghiên cứu' bên dưới trang. Bí mật X1~X3 lần này lần đầu tiên nói mà không có tên.

## Tự làm lại
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Nội dung thẻ · code · prompt: `build/cards.py` (`⟦đáp⟧` trong code = chỗ trống)
- Động cơ bàn thí nghiệm: `build/lab.js` · khung trang: `build/template.html` · khung ví dụ bảng điều khiển: `build/template_dash.html`

10 thẻ được viết lại theo bối cảnh nhà máy, tham khảo cấu trúc thẻ của "Animation with Matplotlib" của @eeanimation. Các con số nhà máy đều là giá trị bịa ra để luyện tập.

---
Viết bởi Ahn Sangsun (Giám đốc điều hành M-Robo) · sangsun.ahn@gmail.com · © 2026 All rights reserved.
AbaBot là nhân vật của phòng nghiên cứu; lời thoại trong truyện chỉ là ví von, không phải khuyến nghị đầu tư.

---

<a id="en"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# The Moving Factory Dashboard

**matplotlib animation cards 10 + capstone exercise — your factory case, nine lab members each explain one card**

Site: https://adminmrobo.github.io/moving_factory_dashboard/index.en.html

This is a one-page book that teaches `FuncAnimation` by making the screens of four factories move: a smart factory, a cement process, fish sorting, and smart manufacturing. It is written in a friendly tone so middle schoolers can follow, and hard words are explained on every card.

## Language

This series can be read in the Korean original and six foreign-language editions.

- How to choose: pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: on your first visit to the Korean page, if your browser language is supported, it moves you to that language edition. If you enter through a translated address, it opens as is.
- Add `?lang=en` (or similar) at the end of the address to open that language directly.
- Language edition files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Card structure

| # | Original | Factory | Teacher | What you learn |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Smart factory | Doctor | Animation = redrawing with small changes (vibration sensor · hair flipbook) |
| 2 | 02/10 | 🔥 Cement process | Assistant Haru | Figure · Axes · Line2D (kiln temperature) |
| 3 | 03/10 | 🔥 Cement process | Fruit Fly Researcher | update and set_ydata (moving the hot spot) |
| 4 | 04/10 | 📊 Smart manufacturing | AbaBot | FuncAnimation · interval · holding ani (packing line) |
| 5 | 05/10 | 🤖 Smart factory | Intern Sia | fps · seamless repetition (robot arm motor) |
| 6 | 06/10 | 🐟 Fish sorting | Intern Moa | Dot and tail (fish sorting line) |
| 7 | 07/10 | 🐟 Fish sorting | Secret X1 | Lines and letters together · blit (grade scale) |
| 8 | 08/10 | 🔥 Cement process | Secret X2 | Color map · vmin/vmax (kiln thermal image) |
| 9 | 09/10 | 📊 Smart manufacturing | Secret X3 | GIF·MP4 saving (production report) |
| 10 | 10/10 | 🏭 Four factories | All members | Diagnosing five faults |
| 11 | Final | 🏭 Four factories | All members | 2×2 control room dashboard |

## What each card does
0. **Lab bench** — move the buttons and bars first; finish the 'Try it' task and get a green light
1. **Fill in the Python blanks (Colab only)** — fill only the `___①` spots and run. Hints · answers · answer code · actual run result (GIF)
2. **Dashboard with a prompt** — a prompt that, pasted into an AI, produces a single-HTML-file dashboard. Example results are in `dashboards/`
3. **Python code with a prompt** — get visualization code from an AI and check it with a checklist

## Figure
The cover (`img/cover.jpg`), the alternate cover, the thumbnail, and the 11 scene pictures (`assets/scenes/card_NN.webp`), one per card, were made with Genspark. The prompts are in [`docs/COVER.md`](docs/COVER.md). The lines in the scene pictures' empty speech bubbles are edited in `SCN` in `build/template.html`.

## Character material
Uses seven kinds of material from the [Fruit Fly Lab character expression library](https://adminmrobo.github.io/fruitfly-lab-expressions/) (expressions · action frames · 3D settings · hair arrangements · factory outfits and actions · series scenes · character DB). You can see them together in the 'Lab member album' at the bottom of the page. Secret X1~X3 speak for the first time in this episode, still without names.

## How to rebuild
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Card content, code, prompts: `build/cards.py` (`⟦answer⟧` in the code = blank)
- Lab bench engine: `build/lab.js` · page template: `build/template.html` · dashboard example template: `build/template_dash.html`

The 10 cards are newly written with factory cases, referring to the card structure of @eeanimation's "Animation with Matplotlib". All factory numbers are made-up values for practice.

---
Written by Ahn Sang-Sun (CEO, M-Robo Inc.) · sangsun.ahn@gmail.com · © 2026 All rights reserved.
AbaBot is a lab character, and its lines in the story are metaphors only, not investment advice.

---

<a id="en"></a>

# The Moving Factory Dashboard

**matplotlib animation cards 10 + capstone exercise — your factory case, nine lab members each explain one card**

Site: https://adminmrobo.github.io/moving_factory_dashboard/index.en.html

This is a one-page book that teaches `FuncAnimation` by making the screens of four factories move: a smart factory, a cement process, fish sorting, and smart manufacturing. It is written in a friendly tone so middle schoolers can follow, and hard words are explained on every card.

## Language

This series can be read in the Korean original and six foreign-language editions.

- How to choose: pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: on your first visit to the Korean page, if your browser language is supported, it moves you to that language edition. If you enter through a translated address, it opens as is.
- Add `?lang=en` (or similar) at the end of the address to open that language directly.
- Language edition files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Card structure

| # | Original | Factory | Teacher | What you learn |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Smart factory | Doctor | Animation = redrawing with small changes (vibration sensor · hair flipbook) |
| 2 | 02/10 | 🔥 Cement process | Assistant Haru | Figure · Axes · Line2D (kiln temperature) |
| 3 | 03/10 | 🔥 Cement process | Fruit Fly Researcher | update and set_ydata (moving the hot spot) |
| 4 | 04/10 | 📊 Smart manufacturing | AbaBot | FuncAnimation · interval · holding ani (packing line) |
| 5 | 05/10 | 🤖 Smart factory | Intern Sia | fps · seamless repetition (robot arm motor) |
| 6 | 06/10 | 🐟 Fish sorting | Intern Moa | Dot and tail (fish sorting line) |
| 7 | 07/10 | 🐟 Fish sorting | Secret X1 | Lines and letters together · blit (grade scale) |
| 8 | 08/10 | 🔥 Cement process | Secret X2 | Color map · vmin/vmax (kiln thermal image) |
| 9 | 09/10 | 📊 Smart manufacturing | Secret X3 | GIF·MP4 saving (production report) |
| 10 | 10/10 | 🏭 Four factories | All members | Diagnosing five faults |
| 11 | Final | 🏭 Four factories | All members | 2×2 control room dashboard |

## What each card does
0. **Lab bench** — move the buttons and bars first; finish the 'Try it' task and get a green light
1. **Fill in the Python blanks (Colab only)** — fill only the `___①` spots and run. Hints · answers · answer code · actual run result (GIF)
2. **Dashboard with a prompt** — a prompt that, pasted into an AI, produces a single-HTML-file dashboard. Example results are in `dashboards/`
3. **Python code with a prompt** — get visualization code from an AI and check it with a checklist

## Figure
The cover (`img/cover.jpg`), the alternate cover, the thumbnail, and the 11 scene pictures (`assets/scenes/card_NN.webp`), one per card, were made with Genspark. The prompts are in [`docs/COVER.md`](docs/COVER.md). The lines in the scene pictures' empty speech bubbles are edited in `SCN` in `build/template.html`.

## Character material
Uses seven kinds of material from the [Fruit Fly Lab character expression library](https://adminmrobo.github.io/fruitfly-lab-expressions/) (expressions · action frames · 3D settings · hair arrangements · factory outfits and actions · series scenes · character DB). You can see them together in the 'Lab member album' at the bottom of the page. Secret X1~X3 speak for the first time in this episode, still without names.

## How to rebuild
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Card content, code, prompts: `build/cards.py` (`⟦answer⟧` in the code = blank)
- Lab bench engine: `build/lab.js` · page template: `build/template.html` · dashboard example template: `build/template_dash.html`

The 10 cards are newly written with factory cases, referring to the card structure of @eeanimation's "Animation with Matplotlib". All factory numbers are made-up values for practice.

---
Written by Ahn Sang-Sun (CEO, M-Robo Inc.) · sangsun.ahn@gmail.com · © 2026 All rights reserved.
AbaBot is a lab character, and its lines in the story are metaphors only, not investment advice.

---

<a id="zh"></a>

# 动态工厂仪表盘

**matplotlib 动画卡片 10 张 + 综合实习 —— 以四家工厂为例，研究室九位成员各讲一张**

网站：https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html

这是一本单页的小书，让智能工厂、水泥工艺、鱼类分拣、智能制造四家工厂的画面动起来，并借此学习 `FuncAnimation`。为了连初中生也能跟着读，采用亲切的口语体，难词在每张卡片里都有解释。

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，如果浏览器语言是支持的语言，就会切换到对应语言版本。通过译文地址进入时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接打开 |
|---|---|---|
| 한국어 | `index.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## 卡片结构

| # | 原版 | 工厂 | 讲解人 | 学习内容 |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 智能工厂 | 博士 | 动画 = 慢慢修改后重画（振动传感器 · 发型翻页） |
| 2 | 02/10 | 🔥 水泥工艺 | 助手小夏 | Figure · Axes · Line2D（窑炉温度） |
| 3 | 03/10 | 🔥 水泥工艺 | 果蝇研究员 | update 与 set_ydata（热点移动） |
| 4 | 04/10 | 📊 智能制造 | 算盘宝 | FuncAnimation · interval · 接住 ani（包装线） |
| 5 | 05/10 | 🤖 智能工厂 | 实习生西娅 | fps · 无缝循环（机器人手臂电机） |
| 6 | 06/10 | 🐟 鱼类分拣 | 实习生茉雅 | 点与尾巴（鱼类分拣线） |
| 7 | 07/10 | 🐟 鱼类分拣 | 未公开 X1 | 线条与文字一起 · blit（等级秤） |
| 8 | 08/10 | 🔥 水泥工艺 | 未公开 X2 | 色图 · vmin/vmax（窑炉热成像） |
| 9 | 09/10 | 📊 智能制造 | 未公开 X3 | GIF·MP4 保存（生产日报） |
| 10 | 10/10 | 🏭 四家工厂 | 全体成员 | 五种故障诊断 |
| 11 | 综合 | 🏭 四家工厂 | 全体成员 | 2×2 中控室仪表盘 |

## 每张卡片做什么
0. **实验台** —— 先用按钮和滑杆动一动，完成'动手试试'任务即可变绿灯
1. **Python 填空（仅限 Colab）** —— 只填 `___①` 处并运行。提供提示、答案、参考代码和实际运行结果（GIF）
2. **用提示词做仪表盘** —— 粘贴到 AI 即可得到一个 HTML 文件的仪表盘提示词。示例结果在 `dashboards/`
3. **用提示词写 Python 代码** —— 请 AI 写可视化代码，并用检查表核对

## 图
封面（`img/cover.jpg`）、替代封面、缩略图，以及每张卡片各一张的场景图 11 张（`assets/scenes/card_NN.webp`）都是用 Genspark 制作的。提示词见 [`docs/COVER.md`](docs/COVER.md)。场景图空白对话框里的台词，在 `build/template.html` 的 `SCN` 中修改。

## 角色资料
使用了[果蝇实验室角色表情库](https://adminmrobo.github.io/fruitfly-lab-expressions/)的七类资料（表情 · 动作帧 · 3D 设定 · 发型造型 · 工厂服装与动作 · 系列场景 · 角色数据库）。可在页面底部的'研究室成员相册'中查看。未公开 X1~X3 在本篇中首次不记名地开口说话。

## 重新生成
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- 卡片内容、代码、提示词：`build/cards.py`（代码中的 `⟦答⟧` = 填空处）
- 实验台引擎：`build/lab.js` · 页面模板：`build/template.html` · 仪表盘示例模板：`build/template_dash.html`

10 张卡片参考了 @eeanimation 的「Animation with Matplotlib」卡片结构，并以工厂案例重新撰写。工厂数字均为练习用虚构值。

---
文字 · 安尚善（(株)M-Robo 代表）· sangsun.ahn@gmail.com · © 2026 All rights reserved.
算盘宝是研究室角色，剧中台词只是比喻，不构成投资建议。

---

<a id="ja"></a>

# 動く工場ダッシュボード

**matplotlib アニメーションのカード10枚＋総合実習 — 4つの工場の事例、研究室の仲間9人が1枚ずつ説明します**

サイト: https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html

スマートファクトリー・セメント工程・魚選別・スマート製造、4つの工場の画面を動かしながら `FuncAnimation` を学ぶ1ページの本です。中学生でもついてこられるように「です・ます調」で書き、難しい言葉はカードごとに解説しています。

## 言語

このシリーズは、韓国語の原本と外国語版6種で読めます。

- 選び方：画面上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて来たとき、ブラウザの言語が対応言語であれば、その言語版に移ります。翻訳版のアドレスから入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版ファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## カードの構成

| # | 原本 | 工場 | 先生 | 学ぶこと |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 スマートファクトリー | 博士 | アニメーション＝少しずつ描き直すこと（振動センサー・ヘアのパラパラ漫画） |
| 2 | 02/10 | 🔥 セメント工程 | 助手ハル | Figure・Axes・Line2D（キルンの温度） |
| 3 | 03/10 | 🔥 セメント工程 | ショウジョウバエ研究員 | update と set_ydata（熱い場所の移動） |
| 4 | 04/10 | 📊 スマート製造 | 球算ボット | FuncAnimation・interval・ani を掴む（梱包ライン） |
| 5 | 05/10 | 🤖 スマートファクトリー | インターンのシア | fps・途切れない繰り返し（ロボットアームのモーター） |
| 6 | 06/10 | 🐟 魚選別 | インターンのモア | 点としっぽ（魚の選別ライン） |
| 7 | 07/10 | 🐟 魚選別 | 未公開X1 | 線と文字をいっしょに・blit（等級の秤） |
| 8 | 08/10 | 🔥 セメント工程 | 未公開X2 | 色の地図・vmin/vmax（かまの熱画像） |
| 9 | 09/10 | 📊 スマート製造 | 未公開X3 | GIF・MP4 保存（生産日報） |
| 10 | 10/10 | 🏭 4つの工場 | 仲間全員 | 故障5種の診断 |
| 11 | 総合 | 🏭 4つの工場 | 仲間全員 | 2×2 管制室ダッシュボード |

## カードごとにやること
0. **実験台** — ボタンやバーで先に動かしてみて、「やってみよう」の課題をクリアすると青信号
1. **Pythonの穴埋め（Colab 専用）** — `___①` の場所だけ埋めて実行。ヒント・答え・正解コード・実際の実行結果（GIF）
2. **プロンプトでダッシュボード** — AIに貼り付けると HTML ファイル1つのダッシュボードが出てくるプロンプト。例の結果は `dashboards/` に
3. **プロンプトでPythonコード** — AIに可視化コードをもらい、チェック表で確認

## 図
表紙（`img/cover.jpg`）・代替の表紙・サムネイルと、カードごとに1枚ずつ付く場面絵11枚（`assets/scenes/card_NN.webp`）は Genspark で作りました。プロンプトは [`docs/COVER.md`](docs/COVER.md) にあります。場面絵の空の吹き出しに入るセリフは `build/template.html` の `SCN` で直します。

## キャラクター資料
[ショウジョウバエ研究室のキャラクター表情ライブラリ](https://adminmrobo.github.io/fruitfly-lab-expressions/)の7種類の資料（表情・動作フレーム・3D設定・ヘアアレンジ・工場の服装と動作・シリーズの場面絵・キャラクターDB）を使っています。ページ下の「研究室の仲間のアルバム」で見られます。未公開X1〜X3 は今回初めて名前のないまま話します。

## 作り直し方
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- カードの内容・コード・プロンプト：`build/cards.py`（コード中の `⟦答⟧` ＝ 空欄）
- 実験台のエンジン：`build/lab.js` · ページの枠：`build/template.html` · ダッシュボード例の枠：`build/template_dash.html`

カード10枚は @eeanimation の「Animation with Matplotlib」のカード構成を参考に、工場の事例で新たに書き直しました。工場の数字はすべて練習用に作った値です。

---
文・安相善（(株)M-Robo 代表）· sangsun.ahn@gmail.com · © 2026 All rights reserved.
球算ボットは研究室のキャラクターで、劇中のセリフは比喩であり、投資の勧誘ではありません。

---

<a id="uz"></a>

# Harakatlanuvchi zavod boshqaruv paneli

**matplotlib animatsiyasi bo‘yicha 10 karta + yakuniy mashq — to‘rt zavod misolida, tadqiqot xonasining to‘qqiz a’zosi har birini tushuntiradi**

Sayt: https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html

Aqlli fabrika, sement jarayoni, baliq saralash va aqlli ishlab chiqarish — to‘rt zavodning ekranini harakatlantirib, `FuncAnimation` ni o‘rganadigan bir sahifalik kitob. O‘rta maktab o‘quvchisi ham qila olsin deb, «-ing» shaklida yozilgan; qiyin so‘zlar har kartada izohlangan.

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilidagi nusxada o‘qish mumkin.

- Tanlash: sahifa yuqorisidagi menyudagi 🌐 til tanlovi yoki o‘ng pastdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreys sahifasiga birinchi kirganda, brauzer tili qo‘llab-quvvatlansa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili orqali kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.til-kodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Karta tuzilmasi

| # | Asl karta | Zavod | O‘qituvchi | Nimani o‘rganasiz |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Aqlli fabrika | Doktor | Animatsiya = asta-sekin qayta chizish (tebranish sensori · soch flipbuki) |
| 2 | 02/10 | 🔥 Sement jarayoni | Yordamchi Haru | Figure · Axes · Line2D (pech harorati) |
| 3 | 03/10 | 🔥 Sement jarayoni | Meva pashshasi tadqiqotchisi | update va set_ydata (issiq joyning siljishi) |
| 4 | 04/10 | 📊 Aqlli ishlab chiqarish | AbaBot | FuncAnimation · interval · ani ni ushlab turish (o‘rash liniyasi) |
| 5 | 05/10 | 🤖 Aqlli fabrika | Stajyor Sia | fps · uzluksiz takror (robot qo‘l motori) |
| 6 | 06/10 | 🐟 Baliq saralash | Stajyor Moa | Nuqta va dum (baliq saralash liniyasi) |
| 7 | 07/10 | 🐟 Baliq saralash | Noma’lum X1 | Chiziq va matn birga · blit (daraja tarozisi) |
| 8 | 08/10 | 🔥 Sement jarayoni | Noma’lum X2 | Rang xaritasi · vmin/vmax (pech issiqlik rasmi) |
| 9 | 09/10 | 📊 Aqlli ishlab chiqarish | Noma’lum X3 | GIF·MP4 saqlash (ishlab chiqarish hisoboti) |
| 10 | 10/10 | 🏭 To‘rt zavod | Tadqiqot xonasining hammasi | Besh nosozlikni tashxislash |
| 11 | Yakuniy | 🏭 To‘rt zavod | Tadqiqot xonasining hammasi | 2×2 nazorat xonasi paneli |

## Har kartada nima qilinadi
0. **Tajriba stoli** — tugma va tayoqcha bilan avval harakatlantirib ko‘ring; 'Sinab ko‘ring' vazifasini bajarsangiz yashil chiroq yonadi
1. **Python bo‘sh joylarni to‘ldirish (faqat Colab)** — faqat `___①` joylarni to‘ldirib ijro eting. Maslahat, javob, javob kodi va haqiqiy ijro natijasi (GIF)
2. **So‘rov bilan boshqaruv paneli** — AI ga joylasangiz, bitta HTML faylli boshqaruv paneli chiqadigan so‘rov. Namunaviy natija `dashboards/` da
3. **So‘rov bilan Python kodi** — AI dan vizualizatsiya kodini oling va tekshiruv ro‘yxati bilan tekshiring

## Rasm
Muqova (`img/cover.jpg`), zaxira muqova va kichik rasmlar hamda har kartaga bittadan qo‘yilgan 11 ta sahna rasmi (`assets/scenes/card_NN.webp`) Genspark yordamida yaratilgan. So‘rovlar [`docs/COVER.md`](docs/COVER.md) da. Sahna rasmidagi bo‘sh nutq pufakchasidagi matn `build/template.html` dagi `SCN` da tahrirlanadi.

## Personaj materiallari
[Meva pashshasi tadqiqot xonasi personaj ifodalari kutubxonasi](https://adminmrobo.github.io/fruitfly-lab-expressions/) dan yetti tur material (ifoda · harakat kadrlari · 3D sozlama · soch turmagi · zavod kiyimi va harakati · seriya sahnasi · personaj ma’lumotlar bazasi) ishlatiladi. Sahifa pastidagi 'Tadqiqot xonasi albomi' da ko‘rish mumkin. Noma’lum X1~X3 bu qismda ilk bor nomsiz gapiradi.

## Qayta yaratish
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Karta matni, kod va so‘rovlar: `build/cards.py` (kodda `⟦javob⟧` = bo‘sh joy)
- Tajriba stoli dvigateli: `build/lab.js` · sahifa shabloni: `build/template.html` · boshqaruv paneli namunasi shabloni: `build/template_dash.html`

10 karta @eeanimation ning «Animation with Matplotlib» karta tuzilmasidan ilhomlanib, zavod misolida yangidan yozilgan. Zavod raqamlari hammasi mashq uchun o‘ylab topilgan.

---
Muallif — Ahn Sang-Sun (M-Robo kompaniyasi rahbari) · sangsun.ahn@gmail.com · © 2026 Barcha huquqlar himoyalangan.
AbaBot — tadqiqot xonasi personaji; sahnadagi gaplar faqat o‘xshatish, investitsiya tavsiyasi emas.

---

<a id="ru"></a>

# Движущаяся фабрика

**Анимация matplotlib: 10 карточек + итоговая работа — примеры четырёх фабрик, девять членов лаборатории объясняют по одной карточке**

Сайт: https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html

Это книжка на одной странице, в которой вы оживляете экраны четырёх фабрик — умной фабрики, цементного процесса, сортировки рыбы и умного производства — и учитесь `FuncAnimation`. Написано просто, с обращением на «ты», трудные слова объяснены в каждой карточке.

## Язык

Серия доступна на корейском оригинале и на шести переводах.

- Как выбрать: в меню вверху страницы — окошко 🌐 Язык, или значок 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, откроется перевод на этом языке. Если вы зашли по адресу перевода — откроется он же.
- Можно добавить `?lang=en` к адресу, чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Состав карточек

| # | Оригинал | Фабрика | Учитель | Чему учимся |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Умная фабрика | Доктор | Анимация = немного менять картинку и перерисовывать (датчик вибрации · перелистыватель причёски) |
| 2 | 02/10 | 🔥 Цементный процесс | Ассистент Хару | Figure · Axes · Line2D (температура печи) |
| 3 | 03/10 | 🔥 Цементный процесс | Исследователь-дрозофила | update и set_ydata (перемещение горячего места) |
| 4 | 04/10 | 📊 Умное производство | АбаБот | FuncAnimation · interval · удержание ani (линия упаковки) |
| 5 | 05/10 | 🤖 Умная фабрика | Стажёрка Сия | fps · бесшовный повтор (мотор роботизированной руки) |
| 6 | 06/10 | 🐟 Сортировка рыбы | Стажёрка Моа | Точка и хвост (линия сортировки рыбы) |
| 7 | 07/10 | 🐟 Сортировка рыбы | Секрет X1 | Линии и буквы вместе · blit (весы сортировки) |
| 8 | 08/10 | 🔥 Цементный процесс | Секрет X2 | Цветовые карты · vmin/vmax (тепловизор печи) |
| 9 | 09/10 | 📊 Умное производство | Секрет X3 | Сохранение в GIF·MP4 (суточный отчёт) |
| 10 | 10/10 | 🏭 Четыре фабрики | все члены лаборатории | Диагностика пяти ошибок |
| 11 | Итог | 🏭 Четыре фабрики | все члены лаборатории | Дашборд диспетчерской 2×2 |

## Что делаем в каждой карточке
0. **Стенд** — сначала двигаете кнопки и ползунки, выполнив задание «Попробуйте», загорается зелёный огонёк
1. **Заполнить пропуски в Python (только Colab)** — заполните `___①` и запустите. Подсказки, ответ, правильный код и результат реального запуска (GIF)
2. **Дашборд по промпту** — промпт, который при вставке в ИИ даёт дашборд из одного HTML-файла. Пример результата — в `dashboards/`
3. **Python-код по промпту** — получите код визуализации от ИИ и проверьте по чек-листу

## Рисунок
Обложка (`img/cover.jpg`), запасная обложка и миниатюры, а также 11 сюжетных картинок (по одной на карточку, `assets/scenes/card_NN.webp`) сделаны в Genspark. Промпты — в [`docs/COVER.md`](docs/COVER.md). Текст в пустых облачках сюжетных картинок правится в `SCN` в `build/template.html`.

## Материалы персонажей
Используются семь материалов из [библиотеки выражений персонажей лаборатории дрозофил](https://adminmrobo.github.io/fruitfly-lab-expressions/) (выражения · кадры движения · 3D-настройка · причёски · костюмы и позы · сюжетные сцены · база персонажей). Их можно просмотреть в «Альбоме членов лаборатории» внизу страницы. Секреты X1–X3 в этом выпуске впервые говорят, хотя без имён.

## Как пересобрать
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Содержание карточек, код, промпты: `build/cards.py` (в коде `⟦ответ⟧` = пропуск)
- Движок стенда: `build/lab.js` · шаблон страницы: `build/template.html` · шаблон примера дашборда: `build/template_dash.html`

10 карточек написаны заново на примерах фабрик по структуре «Animation with Matplotlib» @eeanimation. Цифры фабрик придуманы для тренировки.

---
Автор · Ан Сансун (генеральный директор M-Robo) · sangsun.ahn@gmail.com · © 2026 All rights reserved.
АбаБот — персонаж лаборатории, его реплики в сюжете — метафора, а не инвестиционная рекомендация.

---

<a id="vi"></a>

# Bảng điều khiển nhà máy chuyển động

**Thẻ hoạt ảnh matplotlib 10 tấm + bài tập tổng hợp — qua bốn nhà máy, chín thành viên nhóm nghiên cứu giải thích từng thẻ**

Trang web: https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html

Đây là một trang sách giúp bạn làm cho màn hình nhà máy chuyển động và học `FuncAnimation` qua bốn nhà máy: nhà máy thông minh, công đoạn xi măng, phân loại cá, sản xuất thông minh. Viết theo giọng thân thiện để học sinh cấp hai cũng làm theo được, và các từ khó được giải thích trong từng thẻ.

## Ngôn ngữ

Bộ sách này có bản tiếng Hàn gốc và sáu bản dịch ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc thẻ

| # | Thẻ gốc | Nhà máy | Giáo viên | Học gì |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Nhà máy thông minh | Tiến sĩ | Hoạt ảnh = vẽ lại từng chút một (cảm biến rung · flipbook tóc) |
| 2 | 02/10 | 🔥 Công đoạn xi măng | Trợ lý Haru | Figure · Axes · Line2D (nhiệt độ lò nung) |
| 3 | 03/10 | 🔥 Công đoạn xi măng | Nhà nghiên cứu Ruồi giấm | update và set_ydata (di chuyển vị trí nóng) |
| 4 | 04/10 | 📊 Sản xuất thông minh | AbaBot | FuncAnimation · interval · giữ ani (dây chuyền đóng gói) |
| 5 | 05/10 | 🤖 Nhà máy thông minh | Thực tập sinh Sia | fps · lặp liền mạch (motor cánh tay robot) |
| 6 | 06/10 | 🐟 Phân loại cá | Thực tập sinh Moa | Điểm và đuôi (dây chuyền phân loại cá) |
| 7 | 07/10 | 🐟 Phân loại cá | Bí mật X1 | Đường và chữ cùng nhau · blit (cân phân hạng) |
| 8 | 08/10 | 🔥 Công đoạn xi măng | Bí mật X2 | Bản đồ màu · vmin/vmax (nhiệt lò nung) |
| 9 | 09/10 | 📊 Sản xuất thông minh | Bí mật X3 | Lưu GIF·MP4 (nhật ký sản xuất) |
| 10 | 10/10 | 🏭 Bốn nhà máy | Toàn bộ nhóm nghiên cứu | Chẩn đoán năm lỗi |
| 11 | Tổng hợp | 🏭 Bốn nhà máy | Toàn bộ nhóm nghiên cứu | Bảng điều khiển phòng giám sát 2×2 |

## Việc làm trong từng thẻ
0. **Bàn thí nghiệm** — thử di chuyển bằng nút và thanh trước; hoàn thành bài 'Thử làm' thì đèn xanh
1. **Điền chỗ trống Python (chỉ dùng Colab)** — chỉ điền vào chỗ `___①` rồi chạy. Có gợi ý, đáp án, code đáp án và kết quả chạy thực tế (GIF)
2. **Bảng điều khiển bằng prompt** — prompt để dán vào AI và nhận về bảng điều khiển là một tệp HTML. Kết quả ví dụ ở `dashboards/`
3. **Code Python bằng prompt** — nhận code trực quan hóa từ AI và kiểm tra bằng bảng kiểm

## Hình
Ảnh bìa (`img/cover.jpg`), ảnh bìa thay thế, ảnh thu nhỏ và 11 ảnh cảnh (`assets/scenes/card_NN.webp`), mỗi thẻ một tấm, được làm bằng Genspark. Prompt nằm trong [`docs/COVER.md`](docs/COVER.md). Lời thoại điền vào bong bóng trống của ảnh cảnh được chỉnh trong `SCN` của `build/template.html`.

## Tài liệu nhân vật
Sử dụng bảy loại tài liệu từ [Thư viện biểu cảm nhân vật phòng thí nghiệm ruồi giấm](https://adminmrobo.github.io/fruitfly-lab-expressions/) (biểu cảm · khung động tác · thiết lập 3D · kiểu tóc · trang phục nhà máy và động tác · tranh cảnh loạt phim · DB nhân vật). Có thể xem ở phần 'Album thành viên nhóm nghiên cứu' bên dưới trang. Bí mật X1~X3 lần này lần đầu tiên nói mà không có tên.

## Tự làm lại
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Nội dung thẻ · code · prompt: `build/cards.py` (`⟦đáp⟧` trong code = chỗ trống)
- Động cơ bàn thí nghiệm: `build/lab.js` · khung trang: `build/template.html` · khung ví dụ bảng điều khiển: `build/template_dash.html`

10 thẻ được viết lại theo bối cảnh nhà máy, tham khảo cấu trúc thẻ của "Animation with Matplotlib" của @eeanimation. Các con số nhà máy đều là giá trị bịa ra để luyện tập.

---
Viết bởi Ahn Sangsun (Giám đốc điều hành M-Robo) · sangsun.ahn@gmail.com · © 2026 All rights reserved.
AbaBot là nhân vật của phòng nghiên cứu; lời thoại trong truyện chỉ là ví von, không phải khuyến nghị đầu tư.

---

<a id="zh"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 动态工厂仪表盘

**matplotlib 动画卡片 10 张 + 综合实习 —— 以四家工厂为例，研究室九位成员各讲一张**

网站：https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html

这是一本单页的小书，让智能工厂、水泥工艺、鱼类分拣、智能制造四家工厂的画面动起来，并借此学习 `FuncAnimation`。为了连初中生也能跟着读，采用亲切的口语体，难词在每张卡片里都有解释。

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，如果浏览器语言是支持的语言，就会切换到对应语言版本。通过译文地址进入时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接打开 |
|---|---|---|
| 한국어 | `index.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## 卡片结构

| # | 原版 | 工厂 | 讲解人 | 学习内容 |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 智能工厂 | 博士 | 动画 = 慢慢修改后重画（振动传感器 · 发型翻页） |
| 2 | 02/10 | 🔥 水泥工艺 | 助手小夏 | Figure · Axes · Line2D（窑炉温度） |
| 3 | 03/10 | 🔥 水泥工艺 | 果蝇研究员 | update 与 set_ydata（热点移动） |
| 4 | 04/10 | 📊 智能制造 | 算盘宝 | FuncAnimation · interval · 接住 ani（包装线） |
| 5 | 05/10 | 🤖 智能工厂 | 实习生西娅 | fps · 无缝循环（机器人手臂电机） |
| 6 | 06/10 | 🐟 鱼类分拣 | 实习生茉雅 | 点与尾巴（鱼类分拣线） |
| 7 | 07/10 | 🐟 鱼类分拣 | 未公开 X1 | 线条与文字一起 · blit（等级秤） |
| 8 | 08/10 | 🔥 水泥工艺 | 未公开 X2 | 色图 · vmin/vmax（窑炉热成像） |
| 9 | 09/10 | 📊 智能制造 | 未公开 X3 | GIF·MP4 保存（生产日报） |
| 10 | 10/10 | 🏭 四家工厂 | 全体成员 | 五种故障诊断 |
| 11 | 综合 | 🏭 四家工厂 | 全体成员 | 2×2 中控室仪表盘 |

## 每张卡片做什么
0. **实验台** —— 先用按钮和滑杆动一动，完成'动手试试'任务即可变绿灯
1. **Python 填空（仅限 Colab）** —— 只填 `___①` 处并运行。提供提示、答案、参考代码和实际运行结果（GIF）
2. **用提示词做仪表盘** —— 粘贴到 AI 即可得到一个 HTML 文件的仪表盘提示词。示例结果在 `dashboards/`
3. **用提示词写 Python 代码** —— 请 AI 写可视化代码，并用检查表核对

## 图
封面（`img/cover.jpg`）、替代封面、缩略图，以及每张卡片各一张的场景图 11 张（`assets/scenes/card_NN.webp`）都是用 Genspark 制作的。提示词见 [`docs/COVER.md`](docs/COVER.md)。场景图空白对话框里的台词，在 `build/template.html` 的 `SCN` 中修改。

## 角色资料
使用了[果蝇实验室角色表情库](https://adminmrobo.github.io/fruitfly-lab-expressions/)的七类资料（表情 · 动作帧 · 3D 设定 · 发型造型 · 工厂服装与动作 · 系列场景 · 角色数据库）。可在页面底部的'研究室成员相册'中查看。未公开 X1~X3 在本篇中首次不记名地开口说话。

## 重新生成
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- 卡片内容、代码、提示词：`build/cards.py`（代码中的 `⟦答⟧` = 填空处）
- 实验台引擎：`build/lab.js` · 页面模板：`build/template.html` · 仪表盘示例模板：`build/template_dash.html`

10 张卡片参考了 @eeanimation 的「Animation with Matplotlib」卡片结构，并以工厂案例重新撰写。工厂数字均为练习用虚构值。

---
文字 · 安尚善（(株)M-Robo 代表）· sangsun.ahn@gmail.com · © 2026 All rights reserved.
算盘宝是研究室角色，剧中台词只是比喻，不构成投资建议。

---

<a id="en"></a>

# The Moving Factory Dashboard

**matplotlib animation cards 10 + capstone exercise — your factory case, nine lab members each explain one card**

Site: https://adminmrobo.github.io/moving_factory_dashboard/index.en.html

This is a one-page book that teaches `FuncAnimation` by making the screens of four factories move: a smart factory, a cement process, fish sorting, and smart manufacturing. It is written in a friendly tone so middle schoolers can follow, and hard words are explained on every card.

## Language

This series can be read in the Korean original and six foreign-language editions.

- How to choose: pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: on your first visit to the Korean page, if your browser language is supported, it moves you to that language edition. If you enter through a translated address, it opens as is.
- Add `?lang=en` (or similar) at the end of the address to open that language directly.
- Language edition files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Card structure

| # | Original | Factory | Teacher | What you learn |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Smart factory | Doctor | Animation = redrawing with small changes (vibration sensor · hair flipbook) |
| 2 | 02/10 | 🔥 Cement process | Assistant Haru | Figure · Axes · Line2D (kiln temperature) |
| 3 | 03/10 | 🔥 Cement process | Fruit Fly Researcher | update and set_ydata (moving the hot spot) |
| 4 | 04/10 | 📊 Smart manufacturing | AbaBot | FuncAnimation · interval · holding ani (packing line) |
| 5 | 05/10 | 🤖 Smart factory | Intern Sia | fps · seamless repetition (robot arm motor) |
| 6 | 06/10 | 🐟 Fish sorting | Intern Moa | Dot and tail (fish sorting line) |
| 7 | 07/10 | 🐟 Fish sorting | Secret X1 | Lines and letters together · blit (grade scale) |
| 8 | 08/10 | 🔥 Cement process | Secret X2 | Color map · vmin/vmax (kiln thermal image) |
| 9 | 09/10 | 📊 Smart manufacturing | Secret X3 | GIF·MP4 saving (production report) |
| 10 | 10/10 | 🏭 Four factories | All members | Diagnosing five faults |
| 11 | Final | 🏭 Four factories | All members | 2×2 control room dashboard |

## What each card does
0. **Lab bench** — move the buttons and bars first; finish the 'Try it' task and get a green light
1. **Fill in the Python blanks (Colab only)** — fill only the `___①` spots and run. Hints · answers · answer code · actual run result (GIF)
2. **Dashboard with a prompt** — a prompt that, pasted into an AI, produces a single-HTML-file dashboard. Example results are in `dashboards/`
3. **Python code with a prompt** — get visualization code from an AI and check it with a checklist

## Figure
The cover (`img/cover.jpg`), the alternate cover, the thumbnail, and the 11 scene pictures (`assets/scenes/card_NN.webp`), one per card, were made with Genspark. The prompts are in [`docs/COVER.md`](docs/COVER.md). The lines in the scene pictures' empty speech bubbles are edited in `SCN` in `build/template.html`.

## Character material
Uses seven kinds of material from the [Fruit Fly Lab character expression library](https://adminmrobo.github.io/fruitfly-lab-expressions/) (expressions · action frames · 3D settings · hair arrangements · factory outfits and actions · series scenes · character DB). You can see them together in the 'Lab member album' at the bottom of the page. Secret X1~X3 speak for the first time in this episode, still without names.

## How to rebuild
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Card content, code, prompts: `build/cards.py` (`⟦answer⟧` in the code = blank)
- Lab bench engine: `build/lab.js` · page template: `build/template.html` · dashboard example template: `build/template_dash.html`

The 10 cards are newly written with factory cases, referring to the card structure of @eeanimation's "Animation with Matplotlib". All factory numbers are made-up values for practice.

---
Written by Ahn Sang-Sun (CEO, M-Robo Inc.) · sangsun.ahn@gmail.com · © 2026 All rights reserved.
AbaBot is a lab character, and its lines in the story are metaphors only, not investment advice.

---

<a id="zh"></a>

# 动态工厂仪表盘

**matplotlib 动画卡片 10 张 + 综合实习 —— 以四家工厂为例，研究室九位成员各讲一张**

网站：https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html

这是一本单页的小书，让智能工厂、水泥工艺、鱼类分拣、智能制造四家工厂的画面动起来，并借此学习 `FuncAnimation`。为了连初中生也能跟着读，采用亲切的口语体，难词在每张卡片里都有解释。

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，如果浏览器语言是支持的语言，就会切换到对应语言版本。通过译文地址进入时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接打开 |
|---|---|---|
| 한국어 | `index.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## 卡片结构

| # | 原版 | 工厂 | 讲解人 | 学习内容 |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 智能工厂 | 博士 | 动画 = 慢慢修改后重画（振动传感器 · 发型翻页） |
| 2 | 02/10 | 🔥 水泥工艺 | 助手小夏 | Figure · Axes · Line2D（窑炉温度） |
| 3 | 03/10 | 🔥 水泥工艺 | 果蝇研究员 | update 与 set_ydata（热点移动） |
| 4 | 04/10 | 📊 智能制造 | 算盘宝 | FuncAnimation · interval · 接住 ani（包装线） |
| 5 | 05/10 | 🤖 智能工厂 | 实习生西娅 | fps · 无缝循环（机器人手臂电机） |
| 6 | 06/10 | 🐟 鱼类分拣 | 实习生茉雅 | 点与尾巴（鱼类分拣线） |
| 7 | 07/10 | 🐟 鱼类分拣 | 未公开 X1 | 线条与文字一起 · blit（等级秤） |
| 8 | 08/10 | 🔥 水泥工艺 | 未公开 X2 | 色图 · vmin/vmax（窑炉热成像） |
| 9 | 09/10 | 📊 智能制造 | 未公开 X3 | GIF·MP4 保存（生产日报） |
| 10 | 10/10 | 🏭 四家工厂 | 全体成员 | 五种故障诊断 |
| 11 | 综合 | 🏭 四家工厂 | 全体成员 | 2×2 中控室仪表盘 |

## 每张卡片做什么
0. **实验台** —— 先用按钮和滑杆动一动，完成'动手试试'任务即可变绿灯
1. **Python 填空（仅限 Colab）** —— 只填 `___①` 处并运行。提供提示、答案、参考代码和实际运行结果（GIF）
2. **用提示词做仪表盘** —— 粘贴到 AI 即可得到一个 HTML 文件的仪表盘提示词。示例结果在 `dashboards/`
3. **用提示词写 Python 代码** —— 请 AI 写可视化代码，并用检查表核对

## 图
封面（`img/cover.jpg`）、替代封面、缩略图，以及每张卡片各一张的场景图 11 张（`assets/scenes/card_NN.webp`）都是用 Genspark 制作的。提示词见 [`docs/COVER.md`](docs/COVER.md)。场景图空白对话框里的台词，在 `build/template.html` 的 `SCN` 中修改。

## 角色资料
使用了[果蝇实验室角色表情库](https://adminmrobo.github.io/fruitfly-lab-expressions/)的七类资料（表情 · 动作帧 · 3D 设定 · 发型造型 · 工厂服装与动作 · 系列场景 · 角色数据库）。可在页面底部的'研究室成员相册'中查看。未公开 X1~X3 在本篇中首次不记名地开口说话。

## 重新生成
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- 卡片内容、代码、提示词：`build/cards.py`（代码中的 `⟦答⟧` = 填空处）
- 实验台引擎：`build/lab.js` · 页面模板：`build/template.html` · 仪表盘示例模板：`build/template_dash.html`

10 张卡片参考了 @eeanimation 的「Animation with Matplotlib」卡片结构，并以工厂案例重新撰写。工厂数字均为练习用虚构值。

---
文字 · 安尚善（(株)M-Robo 代表）· sangsun.ahn@gmail.com · © 2026 All rights reserved.
算盘宝是研究室角色，剧中台词只是比喻，不构成投资建议。

---

<a id="ja"></a>

# 動く工場ダッシュボード

**matplotlib アニメーションのカード10枚＋総合実習 — 4つの工場の事例、研究室の仲間9人が1枚ずつ説明します**

サイト: https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html

スマートファクトリー・セメント工程・魚選別・スマート製造、4つの工場の画面を動かしながら `FuncAnimation` を学ぶ1ページの本です。中学生でもついてこられるように「です・ます調」で書き、難しい言葉はカードごとに解説しています。

## 言語

このシリーズは、韓国語の原本と外国語版6種で読めます。

- 選び方：画面上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて来たとき、ブラウザの言語が対応言語であれば、その言語版に移ります。翻訳版のアドレスから入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版ファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## カードの構成

| # | 原本 | 工場 | 先生 | 学ぶこと |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 スマートファクトリー | 博士 | アニメーション＝少しずつ描き直すこと（振動センサー・ヘアのパラパラ漫画） |
| 2 | 02/10 | 🔥 セメント工程 | 助手ハル | Figure・Axes・Line2D（キルンの温度） |
| 3 | 03/10 | 🔥 セメント工程 | ショウジョウバエ研究員 | update と set_ydata（熱い場所の移動） |
| 4 | 04/10 | 📊 スマート製造 | 球算ボット | FuncAnimation・interval・ani を掴む（梱包ライン） |
| 5 | 05/10 | 🤖 スマートファクトリー | インターンのシア | fps・途切れない繰り返し（ロボットアームのモーター） |
| 6 | 06/10 | 🐟 魚選別 | インターンのモア | 点としっぽ（魚の選別ライン） |
| 7 | 07/10 | 🐟 魚選別 | 未公開X1 | 線と文字をいっしょに・blit（等級の秤） |
| 8 | 08/10 | 🔥 セメント工程 | 未公開X2 | 色の地図・vmin/vmax（かまの熱画像） |
| 9 | 09/10 | 📊 スマート製造 | 未公開X3 | GIF・MP4 保存（生産日報） |
| 10 | 10/10 | 🏭 4つの工場 | 仲間全員 | 故障5種の診断 |
| 11 | 総合 | 🏭 4つの工場 | 仲間全員 | 2×2 管制室ダッシュボード |

## カードごとにやること
0. **実験台** — ボタンやバーで先に動かしてみて、「やってみよう」の課題をクリアすると青信号
1. **Pythonの穴埋め（Colab 専用）** — `___①` の場所だけ埋めて実行。ヒント・答え・正解コード・実際の実行結果（GIF）
2. **プロンプトでダッシュボード** — AIに貼り付けると HTML ファイル1つのダッシュボードが出てくるプロンプト。例の結果は `dashboards/` に
3. **プロンプトでPythonコード** — AIに可視化コードをもらい、チェック表で確認

## 図
表紙（`img/cover.jpg`）・代替の表紙・サムネイルと、カードごとに1枚ずつ付く場面絵11枚（`assets/scenes/card_NN.webp`）は Genspark で作りました。プロンプトは [`docs/COVER.md`](docs/COVER.md) にあります。場面絵の空の吹き出しに入るセリフは `build/template.html` の `SCN` で直します。

## キャラクター資料
[ショウジョウバエ研究室のキャラクター表情ライブラリ](https://adminmrobo.github.io/fruitfly-lab-expressions/)の7種類の資料（表情・動作フレーム・3D設定・ヘアアレンジ・工場の服装と動作・シリーズの場面絵・キャラクターDB）を使っています。ページ下の「研究室の仲間のアルバム」で見られます。未公開X1〜X3 は今回初めて名前のないまま話します。

## 作り直し方
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- カードの内容・コード・プロンプト：`build/cards.py`（コード中の `⟦答⟧` ＝ 空欄）
- 実験台のエンジン：`build/lab.js` · ページの枠：`build/template.html` · ダッシュボード例の枠：`build/template_dash.html`

カード10枚は @eeanimation の「Animation with Matplotlib」のカード構成を参考に、工場の事例で新たに書き直しました。工場の数字はすべて練習用に作った値です。

---
文・安相善（(株)M-Robo 代表）· sangsun.ahn@gmail.com · © 2026 All rights reserved.
球算ボットは研究室のキャラクターで、劇中のセリフは比喩であり、投資の勧誘ではありません。

---

<a id="uz"></a>

# Harakatlanuvchi zavod boshqaruv paneli

**matplotlib animatsiyasi bo‘yicha 10 karta + yakuniy mashq — to‘rt zavod misolida, tadqiqot xonasining to‘qqiz a’zosi har birini tushuntiradi**

Sayt: https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html

Aqlli fabrika, sement jarayoni, baliq saralash va aqlli ishlab chiqarish — to‘rt zavodning ekranini harakatlantirib, `FuncAnimation` ni o‘rganadigan bir sahifalik kitob. O‘rta maktab o‘quvchisi ham qila olsin deb, «-ing» shaklida yozilgan; qiyin so‘zlar har kartada izohlangan.

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilidagi nusxada o‘qish mumkin.

- Tanlash: sahifa yuqorisidagi menyudagi 🌐 til tanlovi yoki o‘ng pastdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreys sahifasiga birinchi kirganda, brauzer tili qo‘llab-quvvatlansa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili orqali kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.til-kodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Karta tuzilmasi

| # | Asl karta | Zavod | O‘qituvchi | Nimani o‘rganasiz |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Aqlli fabrika | Doktor | Animatsiya = asta-sekin qayta chizish (tebranish sensori · soch flipbuki) |
| 2 | 02/10 | 🔥 Sement jarayoni | Yordamchi Haru | Figure · Axes · Line2D (pech harorati) |
| 3 | 03/10 | 🔥 Sement jarayoni | Meva pashshasi tadqiqotchisi | update va set_ydata (issiq joyning siljishi) |
| 4 | 04/10 | 📊 Aqlli ishlab chiqarish | AbaBot | FuncAnimation · interval · ani ni ushlab turish (o‘rash liniyasi) |
| 5 | 05/10 | 🤖 Aqlli fabrika | Stajyor Sia | fps · uzluksiz takror (robot qo‘l motori) |
| 6 | 06/10 | 🐟 Baliq saralash | Stajyor Moa | Nuqta va dum (baliq saralash liniyasi) |
| 7 | 07/10 | 🐟 Baliq saralash | Noma’lum X1 | Chiziq va matn birga · blit (daraja tarozisi) |
| 8 | 08/10 | 🔥 Sement jarayoni | Noma’lum X2 | Rang xaritasi · vmin/vmax (pech issiqlik rasmi) |
| 9 | 09/10 | 📊 Aqlli ishlab chiqarish | Noma’lum X3 | GIF·MP4 saqlash (ishlab chiqarish hisoboti) |
| 10 | 10/10 | 🏭 To‘rt zavod | Tadqiqot xonasining hammasi | Besh nosozlikni tashxislash |
| 11 | Yakuniy | 🏭 To‘rt zavod | Tadqiqot xonasining hammasi | 2×2 nazorat xonasi paneli |

## Har kartada nima qilinadi
0. **Tajriba stoli** — tugma va tayoqcha bilan avval harakatlantirib ko‘ring; 'Sinab ko‘ring' vazifasini bajarsangiz yashil chiroq yonadi
1. **Python bo‘sh joylarni to‘ldirish (faqat Colab)** — faqat `___①` joylarni to‘ldirib ijro eting. Maslahat, javob, javob kodi va haqiqiy ijro natijasi (GIF)
2. **So‘rov bilan boshqaruv paneli** — AI ga joylasangiz, bitta HTML faylli boshqaruv paneli chiqadigan so‘rov. Namunaviy natija `dashboards/` da
3. **So‘rov bilan Python kodi** — AI dan vizualizatsiya kodini oling va tekshiruv ro‘yxati bilan tekshiring

## Rasm
Muqova (`img/cover.jpg`), zaxira muqova va kichik rasmlar hamda har kartaga bittadan qo‘yilgan 11 ta sahna rasmi (`assets/scenes/card_NN.webp`) Genspark yordamida yaratilgan. So‘rovlar [`docs/COVER.md`](docs/COVER.md) da. Sahna rasmidagi bo‘sh nutq pufakchasidagi matn `build/template.html` dagi `SCN` da tahrirlanadi.

## Personaj materiallari
[Meva pashshasi tadqiqot xonasi personaj ifodalari kutubxonasi](https://adminmrobo.github.io/fruitfly-lab-expressions/) dan yetti tur material (ifoda · harakat kadrlari · 3D sozlama · soch turmagi · zavod kiyimi va harakati · seriya sahnasi · personaj ma’lumotlar bazasi) ishlatiladi. Sahifa pastidagi 'Tadqiqot xonasi albomi' da ko‘rish mumkin. Noma’lum X1~X3 bu qismda ilk bor nomsiz gapiradi.

## Qayta yaratish
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Karta matni, kod va so‘rovlar: `build/cards.py` (kodda `⟦javob⟧` = bo‘sh joy)
- Tajriba stoli dvigateli: `build/lab.js` · sahifa shabloni: `build/template.html` · boshqaruv paneli namunasi shabloni: `build/template_dash.html`

10 karta @eeanimation ning «Animation with Matplotlib» karta tuzilmasidan ilhomlanib, zavod misolida yangidan yozilgan. Zavod raqamlari hammasi mashq uchun o‘ylab topilgan.

---
Muallif — Ahn Sang-Sun (M-Robo kompaniyasi rahbari) · sangsun.ahn@gmail.com · © 2026 Barcha huquqlar himoyalangan.
AbaBot — tadqiqot xonasi personaji; sahnadagi gaplar faqat o‘xshatish, investitsiya tavsiyasi emas.

---

<a id="ru"></a>

# Движущаяся фабрика

**Анимация matplotlib: 10 карточек + итоговая работа — примеры четырёх фабрик, девять членов лаборатории объясняют по одной карточке**

Сайт: https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html

Это книжка на одной странице, в которой вы оживляете экраны четырёх фабрик — умной фабрики, цементного процесса, сортировки рыбы и умного производства — и учитесь `FuncAnimation`. Написано просто, с обращением на «ты», трудные слова объяснены в каждой карточке.

## Язык

Серия доступна на корейском оригинале и на шести переводах.

- Как выбрать: в меню вверху страницы — окошко 🌐 Язык, или значок 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, откроется перевод на этом языке. Если вы зашли по адресу перевода — откроется он же.
- Можно добавить `?lang=en` к адресу, чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Состав карточек

| # | Оригинал | Фабрика | Учитель | Чему учимся |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Умная фабрика | Доктор | Анимация = немного менять картинку и перерисовывать (датчик вибрации · перелистыватель причёски) |
| 2 | 02/10 | 🔥 Цементный процесс | Ассистент Хару | Figure · Axes · Line2D (температура печи) |
| 3 | 03/10 | 🔥 Цементный процесс | Исследователь-дрозофила | update и set_ydata (перемещение горячего места) |
| 4 | 04/10 | 📊 Умное производство | АбаБот | FuncAnimation · interval · удержание ani (линия упаковки) |
| 5 | 05/10 | 🤖 Умная фабрика | Стажёрка Сия | fps · бесшовный повтор (мотор роботизированной руки) |
| 6 | 06/10 | 🐟 Сортировка рыбы | Стажёрка Моа | Точка и хвост (линия сортировки рыбы) |
| 7 | 07/10 | 🐟 Сортировка рыбы | Секрет X1 | Линии и буквы вместе · blit (весы сортировки) |
| 8 | 08/10 | 🔥 Цементный процесс | Секрет X2 | Цветовые карты · vmin/vmax (тепловизор печи) |
| 9 | 09/10 | 📊 Умное производство | Секрет X3 | Сохранение в GIF·MP4 (суточный отчёт) |
| 10 | 10/10 | 🏭 Четыре фабрики | все члены лаборатории | Диагностика пяти ошибок |
| 11 | Итог | 🏭 Четыре фабрики | все члены лаборатории | Дашборд диспетчерской 2×2 |

## Что делаем в каждой карточке
0. **Стенд** — сначала двигаете кнопки и ползунки, выполнив задание «Попробуйте», загорается зелёный огонёк
1. **Заполнить пропуски в Python (только Colab)** — заполните `___①` и запустите. Подсказки, ответ, правильный код и результат реального запуска (GIF)
2. **Дашборд по промпту** — промпт, который при вставке в ИИ даёт дашборд из одного HTML-файла. Пример результата — в `dashboards/`
3. **Python-код по промпту** — получите код визуализации от ИИ и проверьте по чек-листу

## Рисунок
Обложка (`img/cover.jpg`), запасная обложка и миниатюры, а также 11 сюжетных картинок (по одной на карточку, `assets/scenes/card_NN.webp`) сделаны в Genspark. Промпты — в [`docs/COVER.md`](docs/COVER.md). Текст в пустых облачках сюжетных картинок правится в `SCN` в `build/template.html`.

## Материалы персонажей
Используются семь материалов из [библиотеки выражений персонажей лаборатории дрозофил](https://adminmrobo.github.io/fruitfly-lab-expressions/) (выражения · кадры движения · 3D-настройка · причёски · костюмы и позы · сюжетные сцены · база персонажей). Их можно просмотреть в «Альбоме членов лаборатории» внизу страницы. Секреты X1–X3 в этом выпуске впервые говорят, хотя без имён.

## Как пересобрать
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Содержание карточек, код, промпты: `build/cards.py` (в коде `⟦ответ⟧` = пропуск)
- Движок стенда: `build/lab.js` · шаблон страницы: `build/template.html` · шаблон примера дашборда: `build/template_dash.html`

10 карточек написаны заново на примерах фабрик по структуре «Animation with Matplotlib» @eeanimation. Цифры фабрик придуманы для тренировки.

---
Автор · Ан Сансун (генеральный директор M-Robo) · sangsun.ahn@gmail.com · © 2026 All rights reserved.
АбаБот — персонаж лаборатории, его реплики в сюжете — метафора, а не инвестиционная рекомендация.

---

<a id="vi"></a>

# Bảng điều khiển nhà máy chuyển động

**Thẻ hoạt ảnh matplotlib 10 tấm + bài tập tổng hợp — qua bốn nhà máy, chín thành viên nhóm nghiên cứu giải thích từng thẻ**

Trang web: https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html

Đây là một trang sách giúp bạn làm cho màn hình nhà máy chuyển động và học `FuncAnimation` qua bốn nhà máy: nhà máy thông minh, công đoạn xi măng, phân loại cá, sản xuất thông minh. Viết theo giọng thân thiện để học sinh cấp hai cũng làm theo được, và các từ khó được giải thích trong từng thẻ.

## Ngôn ngữ

Bộ sách này có bản tiếng Hàn gốc và sáu bản dịch ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc thẻ

| # | Thẻ gốc | Nhà máy | Giáo viên | Học gì |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Nhà máy thông minh | Tiến sĩ | Hoạt ảnh = vẽ lại từng chút một (cảm biến rung · flipbook tóc) |
| 2 | 02/10 | 🔥 Công đoạn xi măng | Trợ lý Haru | Figure · Axes · Line2D (nhiệt độ lò nung) |
| 3 | 03/10 | 🔥 Công đoạn xi măng | Nhà nghiên cứu Ruồi giấm | update và set_ydata (di chuyển vị trí nóng) |
| 4 | 04/10 | 📊 Sản xuất thông minh | AbaBot | FuncAnimation · interval · giữ ani (dây chuyền đóng gói) |
| 5 | 05/10 | 🤖 Nhà máy thông minh | Thực tập sinh Sia | fps · lặp liền mạch (motor cánh tay robot) |
| 6 | 06/10 | 🐟 Phân loại cá | Thực tập sinh Moa | Điểm và đuôi (dây chuyền phân loại cá) |
| 7 | 07/10 | 🐟 Phân loại cá | Bí mật X1 | Đường và chữ cùng nhau · blit (cân phân hạng) |
| 8 | 08/10 | 🔥 Công đoạn xi măng | Bí mật X2 | Bản đồ màu · vmin/vmax (nhiệt lò nung) |
| 9 | 09/10 | 📊 Sản xuất thông minh | Bí mật X3 | Lưu GIF·MP4 (nhật ký sản xuất) |
| 10 | 10/10 | 🏭 Bốn nhà máy | Toàn bộ nhóm nghiên cứu | Chẩn đoán năm lỗi |
| 11 | Tổng hợp | 🏭 Bốn nhà máy | Toàn bộ nhóm nghiên cứu | Bảng điều khiển phòng giám sát 2×2 |

## Việc làm trong từng thẻ
0. **Bàn thí nghiệm** — thử di chuyển bằng nút và thanh trước; hoàn thành bài 'Thử làm' thì đèn xanh
1. **Điền chỗ trống Python (chỉ dùng Colab)** — chỉ điền vào chỗ `___①` rồi chạy. Có gợi ý, đáp án, code đáp án và kết quả chạy thực tế (GIF)
2. **Bảng điều khiển bằng prompt** — prompt để dán vào AI và nhận về bảng điều khiển là một tệp HTML. Kết quả ví dụ ở `dashboards/`
3. **Code Python bằng prompt** — nhận code trực quan hóa từ AI và kiểm tra bằng bảng kiểm

## Hình
Ảnh bìa (`img/cover.jpg`), ảnh bìa thay thế, ảnh thu nhỏ và 11 ảnh cảnh (`assets/scenes/card_NN.webp`), mỗi thẻ một tấm, được làm bằng Genspark. Prompt nằm trong [`docs/COVER.md`](docs/COVER.md). Lời thoại điền vào bong bóng trống của ảnh cảnh được chỉnh trong `SCN` của `build/template.html`.

## Tài liệu nhân vật
Sử dụng bảy loại tài liệu từ [Thư viện biểu cảm nhân vật phòng thí nghiệm ruồi giấm](https://adminmrobo.github.io/fruitfly-lab-expressions/) (biểu cảm · khung động tác · thiết lập 3D · kiểu tóc · trang phục nhà máy và động tác · tranh cảnh loạt phim · DB nhân vật). Có thể xem ở phần 'Album thành viên nhóm nghiên cứu' bên dưới trang. Bí mật X1~X3 lần này lần đầu tiên nói mà không có tên.

## Tự làm lại
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Nội dung thẻ · code · prompt: `build/cards.py` (`⟦đáp⟧` trong code = chỗ trống)
- Động cơ bàn thí nghiệm: `build/lab.js` · khung trang: `build/template.html` · khung ví dụ bảng điều khiển: `build/template_dash.html`

10 thẻ được viết lại theo bối cảnh nhà máy, tham khảo cấu trúc thẻ của "Animation with Matplotlib" của @eeanimation. Các con số nhà máy đều là giá trị bịa ra để luyện tập.

---
Viết bởi Ahn Sangsun (Giám đốc điều hành M-Robo) · sangsun.ahn@gmail.com · © 2026 All rights reserved.
AbaBot là nhân vật của phòng nghiên cứu; lời thoại trong truyện chỉ là ví von, không phải khuyến nghị đầu tư.

---

<a id="ja"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 動く工場ダッシュボード

**matplotlib アニメーションのカード10枚＋総合実習 — 4つの工場の事例、研究室の仲間9人が1枚ずつ説明します**

サイト: https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html

スマートファクトリー・セメント工程・魚選別・スマート製造、4つの工場の画面を動かしながら `FuncAnimation` を学ぶ1ページの本です。中学生でもついてこられるように「です・ます調」で書き、難しい言葉はカードごとに解説しています。

## 言語

このシリーズは、韓国語の原本と外国語版6種で読めます。

- 選び方：画面上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて来たとき、ブラウザの言語が対応言語であれば、その言語版に移ります。翻訳版のアドレスから入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版ファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## カードの構成

| # | 原本 | 工場 | 先生 | 学ぶこと |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 スマートファクトリー | 博士 | アニメーション＝少しずつ描き直すこと（振動センサー・ヘアのパラパラ漫画） |
| 2 | 02/10 | 🔥 セメント工程 | 助手ハル | Figure・Axes・Line2D（キルンの温度） |
| 3 | 03/10 | 🔥 セメント工程 | ショウジョウバエ研究員 | update と set_ydata（熱い場所の移動） |
| 4 | 04/10 | 📊 スマート製造 | 球算ボット | FuncAnimation・interval・ani を掴む（梱包ライン） |
| 5 | 05/10 | 🤖 スマートファクトリー | インターンのシア | fps・途切れない繰り返し（ロボットアームのモーター） |
| 6 | 06/10 | 🐟 魚選別 | インターンのモア | 点としっぽ（魚の選別ライン） |
| 7 | 07/10 | 🐟 魚選別 | 未公開X1 | 線と文字をいっしょに・blit（等級の秤） |
| 8 | 08/10 | 🔥 セメント工程 | 未公開X2 | 色の地図・vmin/vmax（かまの熱画像） |
| 9 | 09/10 | 📊 スマート製造 | 未公開X3 | GIF・MP4 保存（生産日報） |
| 10 | 10/10 | 🏭 4つの工場 | 仲間全員 | 故障5種の診断 |
| 11 | 総合 | 🏭 4つの工場 | 仲間全員 | 2×2 管制室ダッシュボード |

## カードごとにやること
0. **実験台** — ボタンやバーで先に動かしてみて、「やってみよう」の課題をクリアすると青信号
1. **Pythonの穴埋め（Colab 専用）** — `___①` の場所だけ埋めて実行。ヒント・答え・正解コード・実際の実行結果（GIF）
2. **プロンプトでダッシュボード** — AIに貼り付けると HTML ファイル1つのダッシュボードが出てくるプロンプト。例の結果は `dashboards/` に
3. **プロンプトでPythonコード** — AIに可視化コードをもらい、チェック表で確認

## 図
表紙（`img/cover.jpg`）・代替の表紙・サムネイルと、カードごとに1枚ずつ付く場面絵11枚（`assets/scenes/card_NN.webp`）は Genspark で作りました。プロンプトは [`docs/COVER.md`](docs/COVER.md) にあります。場面絵の空の吹き出しに入るセリフは `build/template.html` の `SCN` で直します。

## キャラクター資料
[ショウジョウバエ研究室のキャラクター表情ライブラリ](https://adminmrobo.github.io/fruitfly-lab-expressions/)の7種類の資料（表情・動作フレーム・3D設定・ヘアアレンジ・工場の服装と動作・シリーズの場面絵・キャラクターDB）を使っています。ページ下の「研究室の仲間のアルバム」で見られます。未公開X1〜X3 は今回初めて名前のないまま話します。

## 作り直し方
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- カードの内容・コード・プロンプト：`build/cards.py`（コード中の `⟦答⟧` ＝ 空欄）
- 実験台のエンジン：`build/lab.js` · ページの枠：`build/template.html` · ダッシュボード例の枠：`build/template_dash.html`

カード10枚は @eeanimation の「Animation with Matplotlib」のカード構成を参考に、工場の事例で新たに書き直しました。工場の数字はすべて練習用に作った値です。

---
文・安相善（(株)M-Robo 代表）· sangsun.ahn@gmail.com · © 2026 All rights reserved.
球算ボットは研究室のキャラクターで、劇中のセリフは比喩であり、投資の勧誘ではありません。

---

<a id="en"></a>

# The Moving Factory Dashboard

**matplotlib animation cards 10 + capstone exercise — your factory case, nine lab members each explain one card**

Site: https://adminmrobo.github.io/moving_factory_dashboard/index.en.html

This is a one-page book that teaches `FuncAnimation` by making the screens of four factories move: a smart factory, a cement process, fish sorting, and smart manufacturing. It is written in a friendly tone so middle schoolers can follow, and hard words are explained on every card.

## Language

This series can be read in the Korean original and six foreign-language editions.

- How to choose: pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: on your first visit to the Korean page, if your browser language is supported, it moves you to that language edition. If you enter through a translated address, it opens as is.
- Add `?lang=en` (or similar) at the end of the address to open that language directly.
- Language edition files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Card structure

| # | Original | Factory | Teacher | What you learn |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Smart factory | Doctor | Animation = redrawing with small changes (vibration sensor · hair flipbook) |
| 2 | 02/10 | 🔥 Cement process | Assistant Haru | Figure · Axes · Line2D (kiln temperature) |
| 3 | 03/10 | 🔥 Cement process | Fruit Fly Researcher | update and set_ydata (moving the hot spot) |
| 4 | 04/10 | 📊 Smart manufacturing | AbaBot | FuncAnimation · interval · holding ani (packing line) |
| 5 | 05/10 | 🤖 Smart factory | Intern Sia | fps · seamless repetition (robot arm motor) |
| 6 | 06/10 | 🐟 Fish sorting | Intern Moa | Dot and tail (fish sorting line) |
| 7 | 07/10 | 🐟 Fish sorting | Secret X1 | Lines and letters together · blit (grade scale) |
| 8 | 08/10 | 🔥 Cement process | Secret X2 | Color map · vmin/vmax (kiln thermal image) |
| 9 | 09/10 | 📊 Smart manufacturing | Secret X3 | GIF·MP4 saving (production report) |
| 10 | 10/10 | 🏭 Four factories | All members | Diagnosing five faults |
| 11 | Final | 🏭 Four factories | All members | 2×2 control room dashboard |

## What each card does
0. **Lab bench** — move the buttons and bars first; finish the 'Try it' task and get a green light
1. **Fill in the Python blanks (Colab only)** — fill only the `___①` spots and run. Hints · answers · answer code · actual run result (GIF)
2. **Dashboard with a prompt** — a prompt that, pasted into an AI, produces a single-HTML-file dashboard. Example results are in `dashboards/`
3. **Python code with a prompt** — get visualization code from an AI and check it with a checklist

## Figure
The cover (`img/cover.jpg`), the alternate cover, the thumbnail, and the 11 scene pictures (`assets/scenes/card_NN.webp`), one per card, were made with Genspark. The prompts are in [`docs/COVER.md`](docs/COVER.md). The lines in the scene pictures' empty speech bubbles are edited in `SCN` in `build/template.html`.

## Character material
Uses seven kinds of material from the [Fruit Fly Lab character expression library](https://adminmrobo.github.io/fruitfly-lab-expressions/) (expressions · action frames · 3D settings · hair arrangements · factory outfits and actions · series scenes · character DB). You can see them together in the 'Lab member album' at the bottom of the page. Secret X1~X3 speak for the first time in this episode, still without names.

## How to rebuild
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Card content, code, prompts: `build/cards.py` (`⟦answer⟧` in the code = blank)
- Lab bench engine: `build/lab.js` · page template: `build/template.html` · dashboard example template: `build/template_dash.html`

The 10 cards are newly written with factory cases, referring to the card structure of @eeanimation's "Animation with Matplotlib". All factory numbers are made-up values for practice.

---
Written by Ahn Sang-Sun (CEO, M-Robo Inc.) · sangsun.ahn@gmail.com · © 2026 All rights reserved.
AbaBot is a lab character, and its lines in the story are metaphors only, not investment advice.

---

<a id="zh"></a>

# 动态工厂仪表盘

**matplotlib 动画卡片 10 张 + 综合实习 —— 以四家工厂为例，研究室九位成员各讲一张**

网站：https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html

这是一本单页的小书，让智能工厂、水泥工艺、鱼类分拣、智能制造四家工厂的画面动起来，并借此学习 `FuncAnimation`。为了连初中生也能跟着读，采用亲切的口语体，难词在每张卡片里都有解释。

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，如果浏览器语言是支持的语言，就会切换到对应语言版本。通过译文地址进入时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接打开 |
|---|---|---|
| 한국어 | `index.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## 卡片结构

| # | 原版 | 工厂 | 讲解人 | 学习内容 |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 智能工厂 | 博士 | 动画 = 慢慢修改后重画（振动传感器 · 发型翻页） |
| 2 | 02/10 | 🔥 水泥工艺 | 助手小夏 | Figure · Axes · Line2D（窑炉温度） |
| 3 | 03/10 | 🔥 水泥工艺 | 果蝇研究员 | update 与 set_ydata（热点移动） |
| 4 | 04/10 | 📊 智能制造 | 算盘宝 | FuncAnimation · interval · 接住 ani（包装线） |
| 5 | 05/10 | 🤖 智能工厂 | 实习生西娅 | fps · 无缝循环（机器人手臂电机） |
| 6 | 06/10 | 🐟 鱼类分拣 | 实习生茉雅 | 点与尾巴（鱼类分拣线） |
| 7 | 07/10 | 🐟 鱼类分拣 | 未公开 X1 | 线条与文字一起 · blit（等级秤） |
| 8 | 08/10 | 🔥 水泥工艺 | 未公开 X2 | 色图 · vmin/vmax（窑炉热成像） |
| 9 | 09/10 | 📊 智能制造 | 未公开 X3 | GIF·MP4 保存（生产日报） |
| 10 | 10/10 | 🏭 四家工厂 | 全体成员 | 五种故障诊断 |
| 11 | 综合 | 🏭 四家工厂 | 全体成员 | 2×2 中控室仪表盘 |

## 每张卡片做什么
0. **实验台** —— 先用按钮和滑杆动一动，完成'动手试试'任务即可变绿灯
1. **Python 填空（仅限 Colab）** —— 只填 `___①` 处并运行。提供提示、答案、参考代码和实际运行结果（GIF）
2. **用提示词做仪表盘** —— 粘贴到 AI 即可得到一个 HTML 文件的仪表盘提示词。示例结果在 `dashboards/`
3. **用提示词写 Python 代码** —— 请 AI 写可视化代码，并用检查表核对

## 图
封面（`img/cover.jpg`）、替代封面、缩略图，以及每张卡片各一张的场景图 11 张（`assets/scenes/card_NN.webp`）都是用 Genspark 制作的。提示词见 [`docs/COVER.md`](docs/COVER.md)。场景图空白对话框里的台词，在 `build/template.html` 的 `SCN` 中修改。

## 角色资料
使用了[果蝇实验室角色表情库](https://adminmrobo.github.io/fruitfly-lab-expressions/)的七类资料（表情 · 动作帧 · 3D 设定 · 发型造型 · 工厂服装与动作 · 系列场景 · 角色数据库）。可在页面底部的'研究室成员相册'中查看。未公开 X1~X3 在本篇中首次不记名地开口说话。

## 重新生成
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- 卡片内容、代码、提示词：`build/cards.py`（代码中的 `⟦答⟧` = 填空处）
- 实验台引擎：`build/lab.js` · 页面模板：`build/template.html` · 仪表盘示例模板：`build/template_dash.html`

10 张卡片参考了 @eeanimation 的「Animation with Matplotlib」卡片结构，并以工厂案例重新撰写。工厂数字均为练习用虚构值。

---
文字 · 安尚善（(株)M-Robo 代表）· sangsun.ahn@gmail.com · © 2026 All rights reserved.
算盘宝是研究室角色，剧中台词只是比喻，不构成投资建议。

---

<a id="ja"></a>

# 動く工場ダッシュボード

**matplotlib アニメーションのカード10枚＋総合実習 — 4つの工場の事例、研究室の仲間9人が1枚ずつ説明します**

サイト: https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html

スマートファクトリー・セメント工程・魚選別・スマート製造、4つの工場の画面を動かしながら `FuncAnimation` を学ぶ1ページの本です。中学生でもついてこられるように「です・ます調」で書き、難しい言葉はカードごとに解説しています。

## 言語

このシリーズは、韓国語の原本と外国語版6種で読めます。

- 選び方：画面上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて来たとき、ブラウザの言語が対応言語であれば、その言語版に移ります。翻訳版のアドレスから入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版ファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## カードの構成

| # | 原本 | 工場 | 先生 | 学ぶこと |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 スマートファクトリー | 博士 | アニメーション＝少しずつ描き直すこと（振動センサー・ヘアのパラパラ漫画） |
| 2 | 02/10 | 🔥 セメント工程 | 助手ハル | Figure・Axes・Line2D（キルンの温度） |
| 3 | 03/10 | 🔥 セメント工程 | ショウジョウバエ研究員 | update と set_ydata（熱い場所の移動） |
| 4 | 04/10 | 📊 スマート製造 | 球算ボット | FuncAnimation・interval・ani を掴む（梱包ライン） |
| 5 | 05/10 | 🤖 スマートファクトリー | インターンのシア | fps・途切れない繰り返し（ロボットアームのモーター） |
| 6 | 06/10 | 🐟 魚選別 | インターンのモア | 点としっぽ（魚の選別ライン） |
| 7 | 07/10 | 🐟 魚選別 | 未公開X1 | 線と文字をいっしょに・blit（等級の秤） |
| 8 | 08/10 | 🔥 セメント工程 | 未公開X2 | 色の地図・vmin/vmax（かまの熱画像） |
| 9 | 09/10 | 📊 スマート製造 | 未公開X3 | GIF・MP4 保存（生産日報） |
| 10 | 10/10 | 🏭 4つの工場 | 仲間全員 | 故障5種の診断 |
| 11 | 総合 | 🏭 4つの工場 | 仲間全員 | 2×2 管制室ダッシュボード |

## カードごとにやること
0. **実験台** — ボタンやバーで先に動かしてみて、「やってみよう」の課題をクリアすると青信号
1. **Pythonの穴埋め（Colab 専用）** — `___①` の場所だけ埋めて実行。ヒント・答え・正解コード・実際の実行結果（GIF）
2. **プロンプトでダッシュボード** — AIに貼り付けると HTML ファイル1つのダッシュボードが出てくるプロンプト。例の結果は `dashboards/` に
3. **プロンプトでPythonコード** — AIに可視化コードをもらい、チェック表で確認

## 図
表紙（`img/cover.jpg`）・代替の表紙・サムネイルと、カードごとに1枚ずつ付く場面絵11枚（`assets/scenes/card_NN.webp`）は Genspark で作りました。プロンプトは [`docs/COVER.md`](docs/COVER.md) にあります。場面絵の空の吹き出しに入るセリフは `build/template.html` の `SCN` で直します。

## キャラクター資料
[ショウジョウバエ研究室のキャラクター表情ライブラリ](https://adminmrobo.github.io/fruitfly-lab-expressions/)の7種類の資料（表情・動作フレーム・3D設定・ヘアアレンジ・工場の服装と動作・シリーズの場面絵・キャラクターDB）を使っています。ページ下の「研究室の仲間のアルバム」で見られます。未公開X1〜X3 は今回初めて名前のないまま話します。

## 作り直し方
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- カードの内容・コード・プロンプト：`build/cards.py`（コード中の `⟦答⟧` ＝ 空欄）
- 実験台のエンジン：`build/lab.js` · ページの枠：`build/template.html` · ダッシュボード例の枠：`build/template_dash.html`

カード10枚は @eeanimation の「Animation with Matplotlib」のカード構成を参考に、工場の事例で新たに書き直しました。工場の数字はすべて練習用に作った値です。

---
文・安相善（(株)M-Robo 代表）· sangsun.ahn@gmail.com · © 2026 All rights reserved.
球算ボットは研究室のキャラクターで、劇中のセリフは比喩であり、投資の勧誘ではありません。

---

<a id="uz"></a>

# Harakatlanuvchi zavod boshqaruv paneli

**matplotlib animatsiyasi bo‘yicha 10 karta + yakuniy mashq — to‘rt zavod misolida, tadqiqot xonasining to‘qqiz a’zosi har birini tushuntiradi**

Sayt: https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html

Aqlli fabrika, sement jarayoni, baliq saralash va aqlli ishlab chiqarish — to‘rt zavodning ekranini harakatlantirib, `FuncAnimation` ni o‘rganadigan bir sahifalik kitob. O‘rta maktab o‘quvchisi ham qila olsin deb, «-ing» shaklida yozilgan; qiyin so‘zlar har kartada izohlangan.

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilidagi nusxada o‘qish mumkin.

- Tanlash: sahifa yuqorisidagi menyudagi 🌐 til tanlovi yoki o‘ng pastdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreys sahifasiga birinchi kirganda, brauzer tili qo‘llab-quvvatlansa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili orqali kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.til-kodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Karta tuzilmasi

| # | Asl karta | Zavod | O‘qituvchi | Nimani o‘rganasiz |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Aqlli fabrika | Doktor | Animatsiya = asta-sekin qayta chizish (tebranish sensori · soch flipbuki) |
| 2 | 02/10 | 🔥 Sement jarayoni | Yordamchi Haru | Figure · Axes · Line2D (pech harorati) |
| 3 | 03/10 | 🔥 Sement jarayoni | Meva pashshasi tadqiqotchisi | update va set_ydata (issiq joyning siljishi) |
| 4 | 04/10 | 📊 Aqlli ishlab chiqarish | AbaBot | FuncAnimation · interval · ani ni ushlab turish (o‘rash liniyasi) |
| 5 | 05/10 | 🤖 Aqlli fabrika | Stajyor Sia | fps · uzluksiz takror (robot qo‘l motori) |
| 6 | 06/10 | 🐟 Baliq saralash | Stajyor Moa | Nuqta va dum (baliq saralash liniyasi) |
| 7 | 07/10 | 🐟 Baliq saralash | Noma’lum X1 | Chiziq va matn birga · blit (daraja tarozisi) |
| 8 | 08/10 | 🔥 Sement jarayoni | Noma’lum X2 | Rang xaritasi · vmin/vmax (pech issiqlik rasmi) |
| 9 | 09/10 | 📊 Aqlli ishlab chiqarish | Noma’lum X3 | GIF·MP4 saqlash (ishlab chiqarish hisoboti) |
| 10 | 10/10 | 🏭 To‘rt zavod | Tadqiqot xonasining hammasi | Besh nosozlikni tashxislash |
| 11 | Yakuniy | 🏭 To‘rt zavod | Tadqiqot xonasining hammasi | 2×2 nazorat xonasi paneli |

## Har kartada nima qilinadi
0. **Tajriba stoli** — tugma va tayoqcha bilan avval harakatlantirib ko‘ring; 'Sinab ko‘ring' vazifasini bajarsangiz yashil chiroq yonadi
1. **Python bo‘sh joylarni to‘ldirish (faqat Colab)** — faqat `___①` joylarni to‘ldirib ijro eting. Maslahat, javob, javob kodi va haqiqiy ijro natijasi (GIF)
2. **So‘rov bilan boshqaruv paneli** — AI ga joylasangiz, bitta HTML faylli boshqaruv paneli chiqadigan so‘rov. Namunaviy natija `dashboards/` da
3. **So‘rov bilan Python kodi** — AI dan vizualizatsiya kodini oling va tekshiruv ro‘yxati bilan tekshiring

## Rasm
Muqova (`img/cover.jpg`), zaxira muqova va kichik rasmlar hamda har kartaga bittadan qo‘yilgan 11 ta sahna rasmi (`assets/scenes/card_NN.webp`) Genspark yordamida yaratilgan. So‘rovlar [`docs/COVER.md`](docs/COVER.md) da. Sahna rasmidagi bo‘sh nutq pufakchasidagi matn `build/template.html` dagi `SCN` da tahrirlanadi.

## Personaj materiallari
[Meva pashshasi tadqiqot xonasi personaj ifodalari kutubxonasi](https://adminmrobo.github.io/fruitfly-lab-expressions/) dan yetti tur material (ifoda · harakat kadrlari · 3D sozlama · soch turmagi · zavod kiyimi va harakati · seriya sahnasi · personaj ma’lumotlar bazasi) ishlatiladi. Sahifa pastidagi 'Tadqiqot xonasi albomi' da ko‘rish mumkin. Noma’lum X1~X3 bu qismda ilk bor nomsiz gapiradi.

## Qayta yaratish
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Karta matni, kod va so‘rovlar: `build/cards.py` (kodda `⟦javob⟧` = bo‘sh joy)
- Tajriba stoli dvigateli: `build/lab.js` · sahifa shabloni: `build/template.html` · boshqaruv paneli namunasi shabloni: `build/template_dash.html`

10 karta @eeanimation ning «Animation with Matplotlib» karta tuzilmasidan ilhomlanib, zavod misolida yangidan yozilgan. Zavod raqamlari hammasi mashq uchun o‘ylab topilgan.

---
Muallif — Ahn Sang-Sun (M-Robo kompaniyasi rahbari) · sangsun.ahn@gmail.com · © 2026 Barcha huquqlar himoyalangan.
AbaBot — tadqiqot xonasi personaji; sahnadagi gaplar faqat o‘xshatish, investitsiya tavsiyasi emas.

---

<a id="ru"></a>

# Движущаяся фабрика

**Анимация matplotlib: 10 карточек + итоговая работа — примеры четырёх фабрик, девять членов лаборатории объясняют по одной карточке**

Сайт: https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html

Это книжка на одной странице, в которой вы оживляете экраны четырёх фабрик — умной фабрики, цементного процесса, сортировки рыбы и умного производства — и учитесь `FuncAnimation`. Написано просто, с обращением на «ты», трудные слова объяснены в каждой карточке.

## Язык

Серия доступна на корейском оригинале и на шести переводах.

- Как выбрать: в меню вверху страницы — окошко 🌐 Язык, или значок 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, откроется перевод на этом языке. Если вы зашли по адресу перевода — откроется он же.
- Можно добавить `?lang=en` к адресу, чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Состав карточек

| # | Оригинал | Фабрика | Учитель | Чему учимся |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Умная фабрика | Доктор | Анимация = немного менять картинку и перерисовывать (датчик вибрации · перелистыватель причёски) |
| 2 | 02/10 | 🔥 Цементный процесс | Ассистент Хару | Figure · Axes · Line2D (температура печи) |
| 3 | 03/10 | 🔥 Цементный процесс | Исследователь-дрозофила | update и set_ydata (перемещение горячего места) |
| 4 | 04/10 | 📊 Умное производство | АбаБот | FuncAnimation · interval · удержание ani (линия упаковки) |
| 5 | 05/10 | 🤖 Умная фабрика | Стажёрка Сия | fps · бесшовный повтор (мотор роботизированной руки) |
| 6 | 06/10 | 🐟 Сортировка рыбы | Стажёрка Моа | Точка и хвост (линия сортировки рыбы) |
| 7 | 07/10 | 🐟 Сортировка рыбы | Секрет X1 | Линии и буквы вместе · blit (весы сортировки) |
| 8 | 08/10 | 🔥 Цементный процесс | Секрет X2 | Цветовые карты · vmin/vmax (тепловизор печи) |
| 9 | 09/10 | 📊 Умное производство | Секрет X3 | Сохранение в GIF·MP4 (суточный отчёт) |
| 10 | 10/10 | 🏭 Четыре фабрики | все члены лаборатории | Диагностика пяти ошибок |
| 11 | Итог | 🏭 Четыре фабрики | все члены лаборатории | Дашборд диспетчерской 2×2 |

## Что делаем в каждой карточке
0. **Стенд** — сначала двигаете кнопки и ползунки, выполнив задание «Попробуйте», загорается зелёный огонёк
1. **Заполнить пропуски в Python (только Colab)** — заполните `___①` и запустите. Подсказки, ответ, правильный код и результат реального запуска (GIF)
2. **Дашборд по промпту** — промпт, который при вставке в ИИ даёт дашборд из одного HTML-файла. Пример результата — в `dashboards/`
3. **Python-код по промпту** — получите код визуализации от ИИ и проверьте по чек-листу

## Рисунок
Обложка (`img/cover.jpg`), запасная обложка и миниатюры, а также 11 сюжетных картинок (по одной на карточку, `assets/scenes/card_NN.webp`) сделаны в Genspark. Промпты — в [`docs/COVER.md`](docs/COVER.md). Текст в пустых облачках сюжетных картинок правится в `SCN` в `build/template.html`.

## Материалы персонажей
Используются семь материалов из [библиотеки выражений персонажей лаборатории дрозофил](https://adminmrobo.github.io/fruitfly-lab-expressions/) (выражения · кадры движения · 3D-настройка · причёски · костюмы и позы · сюжетные сцены · база персонажей). Их можно просмотреть в «Альбоме членов лаборатории» внизу страницы. Секреты X1–X3 в этом выпуске впервые говорят, хотя без имён.

## Как пересобрать
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Содержание карточек, код, промпты: `build/cards.py` (в коде `⟦ответ⟧` = пропуск)
- Движок стенда: `build/lab.js` · шаблон страницы: `build/template.html` · шаблон примера дашборда: `build/template_dash.html`

10 карточек написаны заново на примерах фабрик по структуре «Animation with Matplotlib» @eeanimation. Цифры фабрик придуманы для тренировки.

---
Автор · Ан Сансун (генеральный директор M-Robo) · sangsun.ahn@gmail.com · © 2026 All rights reserved.
АбаБот — персонаж лаборатории, его реплики в сюжете — метафора, а не инвестиционная рекомендация.

---

<a id="vi"></a>

# Bảng điều khiển nhà máy chuyển động

**Thẻ hoạt ảnh matplotlib 10 tấm + bài tập tổng hợp — qua bốn nhà máy, chín thành viên nhóm nghiên cứu giải thích từng thẻ**

Trang web: https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html

Đây là một trang sách giúp bạn làm cho màn hình nhà máy chuyển động và học `FuncAnimation` qua bốn nhà máy: nhà máy thông minh, công đoạn xi măng, phân loại cá, sản xuất thông minh. Viết theo giọng thân thiện để học sinh cấp hai cũng làm theo được, và các từ khó được giải thích trong từng thẻ.

## Ngôn ngữ

Bộ sách này có bản tiếng Hàn gốc và sáu bản dịch ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc thẻ

| # | Thẻ gốc | Nhà máy | Giáo viên | Học gì |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Nhà máy thông minh | Tiến sĩ | Hoạt ảnh = vẽ lại từng chút một (cảm biến rung · flipbook tóc) |
| 2 | 02/10 | 🔥 Công đoạn xi măng | Trợ lý Haru | Figure · Axes · Line2D (nhiệt độ lò nung) |
| 3 | 03/10 | 🔥 Công đoạn xi măng | Nhà nghiên cứu Ruồi giấm | update và set_ydata (di chuyển vị trí nóng) |
| 4 | 04/10 | 📊 Sản xuất thông minh | AbaBot | FuncAnimation · interval · giữ ani (dây chuyền đóng gói) |
| 5 | 05/10 | 🤖 Nhà máy thông minh | Thực tập sinh Sia | fps · lặp liền mạch (motor cánh tay robot) |
| 6 | 06/10 | 🐟 Phân loại cá | Thực tập sinh Moa | Điểm và đuôi (dây chuyền phân loại cá) |
| 7 | 07/10 | 🐟 Phân loại cá | Bí mật X1 | Đường và chữ cùng nhau · blit (cân phân hạng) |
| 8 | 08/10 | 🔥 Công đoạn xi măng | Bí mật X2 | Bản đồ màu · vmin/vmax (nhiệt lò nung) |
| 9 | 09/10 | 📊 Sản xuất thông minh | Bí mật X3 | Lưu GIF·MP4 (nhật ký sản xuất) |
| 10 | 10/10 | 🏭 Bốn nhà máy | Toàn bộ nhóm nghiên cứu | Chẩn đoán năm lỗi |
| 11 | Tổng hợp | 🏭 Bốn nhà máy | Toàn bộ nhóm nghiên cứu | Bảng điều khiển phòng giám sát 2×2 |

## Việc làm trong từng thẻ
0. **Bàn thí nghiệm** — thử di chuyển bằng nút và thanh trước; hoàn thành bài 'Thử làm' thì đèn xanh
1. **Điền chỗ trống Python (chỉ dùng Colab)** — chỉ điền vào chỗ `___①` rồi chạy. Có gợi ý, đáp án, code đáp án và kết quả chạy thực tế (GIF)
2. **Bảng điều khiển bằng prompt** — prompt để dán vào AI và nhận về bảng điều khiển là một tệp HTML. Kết quả ví dụ ở `dashboards/`
3. **Code Python bằng prompt** — nhận code trực quan hóa từ AI và kiểm tra bằng bảng kiểm

## Hình
Ảnh bìa (`img/cover.jpg`), ảnh bìa thay thế, ảnh thu nhỏ và 11 ảnh cảnh (`assets/scenes/card_NN.webp`), mỗi thẻ một tấm, được làm bằng Genspark. Prompt nằm trong [`docs/COVER.md`](docs/COVER.md). Lời thoại điền vào bong bóng trống của ảnh cảnh được chỉnh trong `SCN` của `build/template.html`.

## Tài liệu nhân vật
Sử dụng bảy loại tài liệu từ [Thư viện biểu cảm nhân vật phòng thí nghiệm ruồi giấm](https://adminmrobo.github.io/fruitfly-lab-expressions/) (biểu cảm · khung động tác · thiết lập 3D · kiểu tóc · trang phục nhà máy và động tác · tranh cảnh loạt phim · DB nhân vật). Có thể xem ở phần 'Album thành viên nhóm nghiên cứu' bên dưới trang. Bí mật X1~X3 lần này lần đầu tiên nói mà không có tên.

## Tự làm lại
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Nội dung thẻ · code · prompt: `build/cards.py` (`⟦đáp⟧` trong code = chỗ trống)
- Động cơ bàn thí nghiệm: `build/lab.js` · khung trang: `build/template.html` · khung ví dụ bảng điều khiển: `build/template_dash.html`

10 thẻ được viết lại theo bối cảnh nhà máy, tham khảo cấu trúc thẻ của "Animation with Matplotlib" của @eeanimation. Các con số nhà máy đều là giá trị bịa ra để luyện tập.

---
Viết bởi Ahn Sangsun (Giám đốc điều hành M-Robo) · sangsun.ahn@gmail.com · © 2026 All rights reserved.
AbaBot là nhân vật của phòng nghiên cứu; lời thoại trong truyện chỉ là ví von, không phải khuyến nghị đầu tư.

---

<a id="uz"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Harakatlanuvchi zavod boshqaruv paneli

**matplotlib animatsiyasi bo‘yicha 10 karta + yakuniy mashq — to‘rt zavod misolida, tadqiqot xonasining to‘qqiz a’zosi har birini tushuntiradi**

Sayt: https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html

Aqlli fabrika, sement jarayoni, baliq saralash va aqlli ishlab chiqarish — to‘rt zavodning ekranini harakatlantirib, `FuncAnimation` ni o‘rganadigan bir sahifalik kitob. O‘rta maktab o‘quvchisi ham qila olsin deb, «-ing» shaklida yozilgan; qiyin so‘zlar har kartada izohlangan.

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilidagi nusxada o‘qish mumkin.

- Tanlash: sahifa yuqorisidagi menyudagi 🌐 til tanlovi yoki o‘ng pastdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreys sahifasiga birinchi kirganda, brauzer tili qo‘llab-quvvatlansa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili orqali kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.til-kodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Karta tuzilmasi

| # | Asl karta | Zavod | O‘qituvchi | Nimani o‘rganasiz |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Aqlli fabrika | Doktor | Animatsiya = asta-sekin qayta chizish (tebranish sensori · soch flipbuki) |
| 2 | 02/10 | 🔥 Sement jarayoni | Yordamchi Haru | Figure · Axes · Line2D (pech harorati) |
| 3 | 03/10 | 🔥 Sement jarayoni | Meva pashshasi tadqiqotchisi | update va set_ydata (issiq joyning siljishi) |
| 4 | 04/10 | 📊 Aqlli ishlab chiqarish | AbaBot | FuncAnimation · interval · ani ni ushlab turish (o‘rash liniyasi) |
| 5 | 05/10 | 🤖 Aqlli fabrika | Stajyor Sia | fps · uzluksiz takror (robot qo‘l motori) |
| 6 | 06/10 | 🐟 Baliq saralash | Stajyor Moa | Nuqta va dum (baliq saralash liniyasi) |
| 7 | 07/10 | 🐟 Baliq saralash | Noma’lum X1 | Chiziq va matn birga · blit (daraja tarozisi) |
| 8 | 08/10 | 🔥 Sement jarayoni | Noma’lum X2 | Rang xaritasi · vmin/vmax (pech issiqlik rasmi) |
| 9 | 09/10 | 📊 Aqlli ishlab chiqarish | Noma’lum X3 | GIF·MP4 saqlash (ishlab chiqarish hisoboti) |
| 10 | 10/10 | 🏭 To‘rt zavod | Tadqiqot xonasining hammasi | Besh nosozlikni tashxislash |
| 11 | Yakuniy | 🏭 To‘rt zavod | Tadqiqot xonasining hammasi | 2×2 nazorat xonasi paneli |

## Har kartada nima qilinadi
0. **Tajriba stoli** — tugma va tayoqcha bilan avval harakatlantirib ko‘ring; 'Sinab ko‘ring' vazifasini bajarsangiz yashil chiroq yonadi
1. **Python bo‘sh joylarni to‘ldirish (faqat Colab)** — faqat `___①` joylarni to‘ldirib ijro eting. Maslahat, javob, javob kodi va haqiqiy ijro natijasi (GIF)
2. **So‘rov bilan boshqaruv paneli** — AI ga joylasangiz, bitta HTML faylli boshqaruv paneli chiqadigan so‘rov. Namunaviy natija `dashboards/` da
3. **So‘rov bilan Python kodi** — AI dan vizualizatsiya kodini oling va tekshiruv ro‘yxati bilan tekshiring

## Rasm
Muqova (`img/cover.jpg`), zaxira muqova va kichik rasmlar hamda har kartaga bittadan qo‘yilgan 11 ta sahna rasmi (`assets/scenes/card_NN.webp`) Genspark yordamida yaratilgan. So‘rovlar [`docs/COVER.md`](docs/COVER.md) da. Sahna rasmidagi bo‘sh nutq pufakchasidagi matn `build/template.html` dagi `SCN` da tahrirlanadi.

## Personaj materiallari
[Meva pashshasi tadqiqot xonasi personaj ifodalari kutubxonasi](https://adminmrobo.github.io/fruitfly-lab-expressions/) dan yetti tur material (ifoda · harakat kadrlari · 3D sozlama · soch turmagi · zavod kiyimi va harakati · seriya sahnasi · personaj ma’lumotlar bazasi) ishlatiladi. Sahifa pastidagi 'Tadqiqot xonasi albomi' da ko‘rish mumkin. Noma’lum X1~X3 bu qismda ilk bor nomsiz gapiradi.

## Qayta yaratish
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Karta matni, kod va so‘rovlar: `build/cards.py` (kodda `⟦javob⟧` = bo‘sh joy)
- Tajriba stoli dvigateli: `build/lab.js` · sahifa shabloni: `build/template.html` · boshqaruv paneli namunasi shabloni: `build/template_dash.html`

10 karta @eeanimation ning «Animation with Matplotlib» karta tuzilmasidan ilhomlanib, zavod misolida yangidan yozilgan. Zavod raqamlari hammasi mashq uchun o‘ylab topilgan.

---
Muallif — Ahn Sang-Sun (M-Robo kompaniyasi rahbari) · sangsun.ahn@gmail.com · © 2026 Barcha huquqlar himoyalangan.
AbaBot — tadqiqot xonasi personaji; sahnadagi gaplar faqat o‘xshatish, investitsiya tavsiyasi emas.

---

<a id="en"></a>

# The Moving Factory Dashboard

**matplotlib animation cards 10 + capstone exercise — your factory case, nine lab members each explain one card**

Site: https://adminmrobo.github.io/moving_factory_dashboard/index.en.html

This is a one-page book that teaches `FuncAnimation` by making the screens of four factories move: a smart factory, a cement process, fish sorting, and smart manufacturing. It is written in a friendly tone so middle schoolers can follow, and hard words are explained on every card.

## Language

This series can be read in the Korean original and six foreign-language editions.

- How to choose: pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: on your first visit to the Korean page, if your browser language is supported, it moves you to that language edition. If you enter through a translated address, it opens as is.
- Add `?lang=en` (or similar) at the end of the address to open that language directly.
- Language edition files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Card structure

| # | Original | Factory | Teacher | What you learn |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Smart factory | Doctor | Animation = redrawing with small changes (vibration sensor · hair flipbook) |
| 2 | 02/10 | 🔥 Cement process | Assistant Haru | Figure · Axes · Line2D (kiln temperature) |
| 3 | 03/10 | 🔥 Cement process | Fruit Fly Researcher | update and set_ydata (moving the hot spot) |
| 4 | 04/10 | 📊 Smart manufacturing | AbaBot | FuncAnimation · interval · holding ani (packing line) |
| 5 | 05/10 | 🤖 Smart factory | Intern Sia | fps · seamless repetition (robot arm motor) |
| 6 | 06/10 | 🐟 Fish sorting | Intern Moa | Dot and tail (fish sorting line) |
| 7 | 07/10 | 🐟 Fish sorting | Secret X1 | Lines and letters together · blit (grade scale) |
| 8 | 08/10 | 🔥 Cement process | Secret X2 | Color map · vmin/vmax (kiln thermal image) |
| 9 | 09/10 | 📊 Smart manufacturing | Secret X3 | GIF·MP4 saving (production report) |
| 10 | 10/10 | 🏭 Four factories | All members | Diagnosing five faults |
| 11 | Final | 🏭 Four factories | All members | 2×2 control room dashboard |

## What each card does
0. **Lab bench** — move the buttons and bars first; finish the 'Try it' task and get a green light
1. **Fill in the Python blanks (Colab only)** — fill only the `___①` spots and run. Hints · answers · answer code · actual run result (GIF)
2. **Dashboard with a prompt** — a prompt that, pasted into an AI, produces a single-HTML-file dashboard. Example results are in `dashboards/`
3. **Python code with a prompt** — get visualization code from an AI and check it with a checklist

## Figure
The cover (`img/cover.jpg`), the alternate cover, the thumbnail, and the 11 scene pictures (`assets/scenes/card_NN.webp`), one per card, were made with Genspark. The prompts are in [`docs/COVER.md`](docs/COVER.md). The lines in the scene pictures' empty speech bubbles are edited in `SCN` in `build/template.html`.

## Character material
Uses seven kinds of material from the [Fruit Fly Lab character expression library](https://adminmrobo.github.io/fruitfly-lab-expressions/) (expressions · action frames · 3D settings · hair arrangements · factory outfits and actions · series scenes · character DB). You can see them together in the 'Lab member album' at the bottom of the page. Secret X1~X3 speak for the first time in this episode, still without names.

## How to rebuild
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Card content, code, prompts: `build/cards.py` (`⟦answer⟧` in the code = blank)
- Lab bench engine: `build/lab.js` · page template: `build/template.html` · dashboard example template: `build/template_dash.html`

The 10 cards are newly written with factory cases, referring to the card structure of @eeanimation's "Animation with Matplotlib". All factory numbers are made-up values for practice.

---
Written by Ahn Sang-Sun (CEO, M-Robo Inc.) · sangsun.ahn@gmail.com · © 2026 All rights reserved.
AbaBot is a lab character, and its lines in the story are metaphors only, not investment advice.

---

<a id="zh"></a>

# 动态工厂仪表盘

**matplotlib 动画卡片 10 张 + 综合实习 —— 以四家工厂为例，研究室九位成员各讲一张**

网站：https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html

这是一本单页的小书，让智能工厂、水泥工艺、鱼类分拣、智能制造四家工厂的画面动起来，并借此学习 `FuncAnimation`。为了连初中生也能跟着读，采用亲切的口语体，难词在每张卡片里都有解释。

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，如果浏览器语言是支持的语言，就会切换到对应语言版本。通过译文地址进入时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接打开 |
|---|---|---|
| 한국어 | `index.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## 卡片结构

| # | 原版 | 工厂 | 讲解人 | 学习内容 |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 智能工厂 | 博士 | 动画 = 慢慢修改后重画（振动传感器 · 发型翻页） |
| 2 | 02/10 | 🔥 水泥工艺 | 助手小夏 | Figure · Axes · Line2D（窑炉温度） |
| 3 | 03/10 | 🔥 水泥工艺 | 果蝇研究员 | update 与 set_ydata（热点移动） |
| 4 | 04/10 | 📊 智能制造 | 算盘宝 | FuncAnimation · interval · 接住 ani（包装线） |
| 5 | 05/10 | 🤖 智能工厂 | 实习生西娅 | fps · 无缝循环（机器人手臂电机） |
| 6 | 06/10 | 🐟 鱼类分拣 | 实习生茉雅 | 点与尾巴（鱼类分拣线） |
| 7 | 07/10 | 🐟 鱼类分拣 | 未公开 X1 | 线条与文字一起 · blit（等级秤） |
| 8 | 08/10 | 🔥 水泥工艺 | 未公开 X2 | 色图 · vmin/vmax（窑炉热成像） |
| 9 | 09/10 | 📊 智能制造 | 未公开 X3 | GIF·MP4 保存（生产日报） |
| 10 | 10/10 | 🏭 四家工厂 | 全体成员 | 五种故障诊断 |
| 11 | 综合 | 🏭 四家工厂 | 全体成员 | 2×2 中控室仪表盘 |

## 每张卡片做什么
0. **实验台** —— 先用按钮和滑杆动一动，完成'动手试试'任务即可变绿灯
1. **Python 填空（仅限 Colab）** —— 只填 `___①` 处并运行。提供提示、答案、参考代码和实际运行结果（GIF）
2. **用提示词做仪表盘** —— 粘贴到 AI 即可得到一个 HTML 文件的仪表盘提示词。示例结果在 `dashboards/`
3. **用提示词写 Python 代码** —— 请 AI 写可视化代码，并用检查表核对

## 图
封面（`img/cover.jpg`）、替代封面、缩略图，以及每张卡片各一张的场景图 11 张（`assets/scenes/card_NN.webp`）都是用 Genspark 制作的。提示词见 [`docs/COVER.md`](docs/COVER.md)。场景图空白对话框里的台词，在 `build/template.html` 的 `SCN` 中修改。

## 角色资料
使用了[果蝇实验室角色表情库](https://adminmrobo.github.io/fruitfly-lab-expressions/)的七类资料（表情 · 动作帧 · 3D 设定 · 发型造型 · 工厂服装与动作 · 系列场景 · 角色数据库）。可在页面底部的'研究室成员相册'中查看。未公开 X1~X3 在本篇中首次不记名地开口说话。

## 重新生成
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- 卡片内容、代码、提示词：`build/cards.py`（代码中的 `⟦答⟧` = 填空处）
- 实验台引擎：`build/lab.js` · 页面模板：`build/template.html` · 仪表盘示例模板：`build/template_dash.html`

10 张卡片参考了 @eeanimation 的「Animation with Matplotlib」卡片结构，并以工厂案例重新撰写。工厂数字均为练习用虚构值。

---
文字 · 安尚善（(株)M-Robo 代表）· sangsun.ahn@gmail.com · © 2026 All rights reserved.
算盘宝是研究室角色，剧中台词只是比喻，不构成投资建议。

---

<a id="ja"></a>

# 動く工場ダッシュボード

**matplotlib アニメーションのカード10枚＋総合実習 — 4つの工場の事例、研究室の仲間9人が1枚ずつ説明します**

サイト: https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html

スマートファクトリー・セメント工程・魚選別・スマート製造、4つの工場の画面を動かしながら `FuncAnimation` を学ぶ1ページの本です。中学生でもついてこられるように「です・ます調」で書き、難しい言葉はカードごとに解説しています。

## 言語

このシリーズは、韓国語の原本と外国語版6種で読めます。

- 選び方：画面上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて来たとき、ブラウザの言語が対応言語であれば、その言語版に移ります。翻訳版のアドレスから入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版ファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## カードの構成

| # | 原本 | 工場 | 先生 | 学ぶこと |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 スマートファクトリー | 博士 | アニメーション＝少しずつ描き直すこと（振動センサー・ヘアのパラパラ漫画） |
| 2 | 02/10 | 🔥 セメント工程 | 助手ハル | Figure・Axes・Line2D（キルンの温度） |
| 3 | 03/10 | 🔥 セメント工程 | ショウジョウバエ研究員 | update と set_ydata（熱い場所の移動） |
| 4 | 04/10 | 📊 スマート製造 | 球算ボット | FuncAnimation・interval・ani を掴む（梱包ライン） |
| 5 | 05/10 | 🤖 スマートファクトリー | インターンのシア | fps・途切れない繰り返し（ロボットアームのモーター） |
| 6 | 06/10 | 🐟 魚選別 | インターンのモア | 点としっぽ（魚の選別ライン） |
| 7 | 07/10 | 🐟 魚選別 | 未公開X1 | 線と文字をいっしょに・blit（等級の秤） |
| 8 | 08/10 | 🔥 セメント工程 | 未公開X2 | 色の地図・vmin/vmax（かまの熱画像） |
| 9 | 09/10 | 📊 スマート製造 | 未公開X3 | GIF・MP4 保存（生産日報） |
| 10 | 10/10 | 🏭 4つの工場 | 仲間全員 | 故障5種の診断 |
| 11 | 総合 | 🏭 4つの工場 | 仲間全員 | 2×2 管制室ダッシュボード |

## カードごとにやること
0. **実験台** — ボタンやバーで先に動かしてみて、「やってみよう」の課題をクリアすると青信号
1. **Pythonの穴埋め（Colab 専用）** — `___①` の場所だけ埋めて実行。ヒント・答え・正解コード・実際の実行結果（GIF）
2. **プロンプトでダッシュボード** — AIに貼り付けると HTML ファイル1つのダッシュボードが出てくるプロンプト。例の結果は `dashboards/` に
3. **プロンプトでPythonコード** — AIに可視化コードをもらい、チェック表で確認

## 図
表紙（`img/cover.jpg`）・代替の表紙・サムネイルと、カードごとに1枚ずつ付く場面絵11枚（`assets/scenes/card_NN.webp`）は Genspark で作りました。プロンプトは [`docs/COVER.md`](docs/COVER.md) にあります。場面絵の空の吹き出しに入るセリフは `build/template.html` の `SCN` で直します。

## キャラクター資料
[ショウジョウバエ研究室のキャラクター表情ライブラリ](https://adminmrobo.github.io/fruitfly-lab-expressions/)の7種類の資料（表情・動作フレーム・3D設定・ヘアアレンジ・工場の服装と動作・シリーズの場面絵・キャラクターDB）を使っています。ページ下の「研究室の仲間のアルバム」で見られます。未公開X1〜X3 は今回初めて名前のないまま話します。

## 作り直し方
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- カードの内容・コード・プロンプト：`build/cards.py`（コード中の `⟦答⟧` ＝ 空欄）
- 実験台のエンジン：`build/lab.js` · ページの枠：`build/template.html` · ダッシュボード例の枠：`build/template_dash.html`

カード10枚は @eeanimation の「Animation with Matplotlib」のカード構成を参考に、工場の事例で新たに書き直しました。工場の数字はすべて練習用に作った値です。

---
文・安相善（(株)M-Robo 代表）· sangsun.ahn@gmail.com · © 2026 All rights reserved.
球算ボットは研究室のキャラクターで、劇中のセリフは比喩であり、投資の勧誘ではありません。

---

<a id="uz"></a>

# Harakatlanuvchi zavod boshqaruv paneli

**matplotlib animatsiyasi bo‘yicha 10 karta + yakuniy mashq — to‘rt zavod misolida, tadqiqot xonasining to‘qqiz a’zosi har birini tushuntiradi**

Sayt: https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html

Aqlli fabrika, sement jarayoni, baliq saralash va aqlli ishlab chiqarish — to‘rt zavodning ekranini harakatlantirib, `FuncAnimation` ni o‘rganadigan bir sahifalik kitob. O‘rta maktab o‘quvchisi ham qila olsin deb, «-ing» shaklida yozilgan; qiyin so‘zlar har kartada izohlangan.

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilidagi nusxada o‘qish mumkin.

- Tanlash: sahifa yuqorisidagi menyudagi 🌐 til tanlovi yoki o‘ng pastdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreys sahifasiga birinchi kirganda, brauzer tili qo‘llab-quvvatlansa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili orqali kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.til-kodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Karta tuzilmasi

| # | Asl karta | Zavod | O‘qituvchi | Nimani o‘rganasiz |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Aqlli fabrika | Doktor | Animatsiya = asta-sekin qayta chizish (tebranish sensori · soch flipbuki) |
| 2 | 02/10 | 🔥 Sement jarayoni | Yordamchi Haru | Figure · Axes · Line2D (pech harorati) |
| 3 | 03/10 | 🔥 Sement jarayoni | Meva pashshasi tadqiqotchisi | update va set_ydata (issiq joyning siljishi) |
| 4 | 04/10 | 📊 Aqlli ishlab chiqarish | AbaBot | FuncAnimation · interval · ani ni ushlab turish (o‘rash liniyasi) |
| 5 | 05/10 | 🤖 Aqlli fabrika | Stajyor Sia | fps · uzluksiz takror (robot qo‘l motori) |
| 6 | 06/10 | 🐟 Baliq saralash | Stajyor Moa | Nuqta va dum (baliq saralash liniyasi) |
| 7 | 07/10 | 🐟 Baliq saralash | Noma’lum X1 | Chiziq va matn birga · blit (daraja tarozisi) |
| 8 | 08/10 | 🔥 Sement jarayoni | Noma’lum X2 | Rang xaritasi · vmin/vmax (pech issiqlik rasmi) |
| 9 | 09/10 | 📊 Aqlli ishlab chiqarish | Noma’lum X3 | GIF·MP4 saqlash (ishlab chiqarish hisoboti) |
| 10 | 10/10 | 🏭 To‘rt zavod | Tadqiqot xonasining hammasi | Besh nosozlikni tashxislash |
| 11 | Yakuniy | 🏭 To‘rt zavod | Tadqiqot xonasining hammasi | 2×2 nazorat xonasi paneli |

## Har kartada nima qilinadi
0. **Tajriba stoli** — tugma va tayoqcha bilan avval harakatlantirib ko‘ring; 'Sinab ko‘ring' vazifasini bajarsangiz yashil chiroq yonadi
1. **Python bo‘sh joylarni to‘ldirish (faqat Colab)** — faqat `___①` joylarni to‘ldirib ijro eting. Maslahat, javob, javob kodi va haqiqiy ijro natijasi (GIF)
2. **So‘rov bilan boshqaruv paneli** — AI ga joylasangiz, bitta HTML faylli boshqaruv paneli chiqadigan so‘rov. Namunaviy natija `dashboards/` da
3. **So‘rov bilan Python kodi** — AI dan vizualizatsiya kodini oling va tekshiruv ro‘yxati bilan tekshiring

## Rasm
Muqova (`img/cover.jpg`), zaxira muqova va kichik rasmlar hamda har kartaga bittadan qo‘yilgan 11 ta sahna rasmi (`assets/scenes/card_NN.webp`) Genspark yordamida yaratilgan. So‘rovlar [`docs/COVER.md`](docs/COVER.md) da. Sahna rasmidagi bo‘sh nutq pufakchasidagi matn `build/template.html` dagi `SCN` da tahrirlanadi.

## Personaj materiallari
[Meva pashshasi tadqiqot xonasi personaj ifodalari kutubxonasi](https://adminmrobo.github.io/fruitfly-lab-expressions/) dan yetti tur material (ifoda · harakat kadrlari · 3D sozlama · soch turmagi · zavod kiyimi va harakati · seriya sahnasi · personaj ma’lumotlar bazasi) ishlatiladi. Sahifa pastidagi 'Tadqiqot xonasi albomi' da ko‘rish mumkin. Noma’lum X1~X3 bu qismda ilk bor nomsiz gapiradi.

## Qayta yaratish
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Karta matni, kod va so‘rovlar: `build/cards.py` (kodda `⟦javob⟧` = bo‘sh joy)
- Tajriba stoli dvigateli: `build/lab.js` · sahifa shabloni: `build/template.html` · boshqaruv paneli namunasi shabloni: `build/template_dash.html`

10 karta @eeanimation ning «Animation with Matplotlib» karta tuzilmasidan ilhomlanib, zavod misolida yangidan yozilgan. Zavod raqamlari hammasi mashq uchun o‘ylab topilgan.

---
Muallif — Ahn Sang-Sun (M-Robo kompaniyasi rahbari) · sangsun.ahn@gmail.com · © 2026 Barcha huquqlar himoyalangan.
AbaBot — tadqiqot xonasi personaji; sahnadagi gaplar faqat o‘xshatish, investitsiya tavsiyasi emas.

---

<a id="ru"></a>

# Движущаяся фабрика

**Анимация matplotlib: 10 карточек + итоговая работа — примеры четырёх фабрик, девять членов лаборатории объясняют по одной карточке**

Сайт: https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html

Это книжка на одной странице, в которой вы оживляете экраны четырёх фабрик — умной фабрики, цементного процесса, сортировки рыбы и умного производства — и учитесь `FuncAnimation`. Написано просто, с обращением на «ты», трудные слова объяснены в каждой карточке.

## Язык

Серия доступна на корейском оригинале и на шести переводах.

- Как выбрать: в меню вверху страницы — окошко 🌐 Язык, или значок 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, откроется перевод на этом языке. Если вы зашли по адресу перевода — откроется он же.
- Можно добавить `?lang=en` к адресу, чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Состав карточек

| # | Оригинал | Фабрика | Учитель | Чему учимся |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Умная фабрика | Доктор | Анимация = немного менять картинку и перерисовывать (датчик вибрации · перелистыватель причёски) |
| 2 | 02/10 | 🔥 Цементный процесс | Ассистент Хару | Figure · Axes · Line2D (температура печи) |
| 3 | 03/10 | 🔥 Цементный процесс | Исследователь-дрозофила | update и set_ydata (перемещение горячего места) |
| 4 | 04/10 | 📊 Умное производство | АбаБот | FuncAnimation · interval · удержание ani (линия упаковки) |
| 5 | 05/10 | 🤖 Умная фабрика | Стажёрка Сия | fps · бесшовный повтор (мотор роботизированной руки) |
| 6 | 06/10 | 🐟 Сортировка рыбы | Стажёрка Моа | Точка и хвост (линия сортировки рыбы) |
| 7 | 07/10 | 🐟 Сортировка рыбы | Секрет X1 | Линии и буквы вместе · blit (весы сортировки) |
| 8 | 08/10 | 🔥 Цементный процесс | Секрет X2 | Цветовые карты · vmin/vmax (тепловизор печи) |
| 9 | 09/10 | 📊 Умное производство | Секрет X3 | Сохранение в GIF·MP4 (суточный отчёт) |
| 10 | 10/10 | 🏭 Четыре фабрики | все члены лаборатории | Диагностика пяти ошибок |
| 11 | Итог | 🏭 Четыре фабрики | все члены лаборатории | Дашборд диспетчерской 2×2 |

## Что делаем в каждой карточке
0. **Стенд** — сначала двигаете кнопки и ползунки, выполнив задание «Попробуйте», загорается зелёный огонёк
1. **Заполнить пропуски в Python (только Colab)** — заполните `___①` и запустите. Подсказки, ответ, правильный код и результат реального запуска (GIF)
2. **Дашборд по промпту** — промпт, который при вставке в ИИ даёт дашборд из одного HTML-файла. Пример результата — в `dashboards/`
3. **Python-код по промпту** — получите код визуализации от ИИ и проверьте по чек-листу

## Рисунок
Обложка (`img/cover.jpg`), запасная обложка и миниатюры, а также 11 сюжетных картинок (по одной на карточку, `assets/scenes/card_NN.webp`) сделаны в Genspark. Промпты — в [`docs/COVER.md`](docs/COVER.md). Текст в пустых облачках сюжетных картинок правится в `SCN` в `build/template.html`.

## Материалы персонажей
Используются семь материалов из [библиотеки выражений персонажей лаборатории дрозофил](https://adminmrobo.github.io/fruitfly-lab-expressions/) (выражения · кадры движения · 3D-настройка · причёски · костюмы и позы · сюжетные сцены · база персонажей). Их можно просмотреть в «Альбоме членов лаборатории» внизу страницы. Секреты X1–X3 в этом выпуске впервые говорят, хотя без имён.

## Как пересобрать
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Содержание карточек, код, промпты: `build/cards.py` (в коде `⟦ответ⟧` = пропуск)
- Движок стенда: `build/lab.js` · шаблон страницы: `build/template.html` · шаблон примера дашборда: `build/template_dash.html`

10 карточек написаны заново на примерах фабрик по структуре «Animation with Matplotlib» @eeanimation. Цифры фабрик придуманы для тренировки.

---
Автор · Ан Сансун (генеральный директор M-Robo) · sangsun.ahn@gmail.com · © 2026 All rights reserved.
АбаБот — персонаж лаборатории, его реплики в сюжете — метафора, а не инвестиционная рекомендация.

---

<a id="vi"></a>

# Bảng điều khiển nhà máy chuyển động

**Thẻ hoạt ảnh matplotlib 10 tấm + bài tập tổng hợp — qua bốn nhà máy, chín thành viên nhóm nghiên cứu giải thích từng thẻ**

Trang web: https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html

Đây là một trang sách giúp bạn làm cho màn hình nhà máy chuyển động và học `FuncAnimation` qua bốn nhà máy: nhà máy thông minh, công đoạn xi măng, phân loại cá, sản xuất thông minh. Viết theo giọng thân thiện để học sinh cấp hai cũng làm theo được, và các từ khó được giải thích trong từng thẻ.

## Ngôn ngữ

Bộ sách này có bản tiếng Hàn gốc và sáu bản dịch ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc thẻ

| # | Thẻ gốc | Nhà máy | Giáo viên | Học gì |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Nhà máy thông minh | Tiến sĩ | Hoạt ảnh = vẽ lại từng chút một (cảm biến rung · flipbook tóc) |
| 2 | 02/10 | 🔥 Công đoạn xi măng | Trợ lý Haru | Figure · Axes · Line2D (nhiệt độ lò nung) |
| 3 | 03/10 | 🔥 Công đoạn xi măng | Nhà nghiên cứu Ruồi giấm | update và set_ydata (di chuyển vị trí nóng) |
| 4 | 04/10 | 📊 Sản xuất thông minh | AbaBot | FuncAnimation · interval · giữ ani (dây chuyền đóng gói) |
| 5 | 05/10 | 🤖 Nhà máy thông minh | Thực tập sinh Sia | fps · lặp liền mạch (motor cánh tay robot) |
| 6 | 06/10 | 🐟 Phân loại cá | Thực tập sinh Moa | Điểm và đuôi (dây chuyền phân loại cá) |
| 7 | 07/10 | 🐟 Phân loại cá | Bí mật X1 | Đường và chữ cùng nhau · blit (cân phân hạng) |
| 8 | 08/10 | 🔥 Công đoạn xi măng | Bí mật X2 | Bản đồ màu · vmin/vmax (nhiệt lò nung) |
| 9 | 09/10 | 📊 Sản xuất thông minh | Bí mật X3 | Lưu GIF·MP4 (nhật ký sản xuất) |
| 10 | 10/10 | 🏭 Bốn nhà máy | Toàn bộ nhóm nghiên cứu | Chẩn đoán năm lỗi |
| 11 | Tổng hợp | 🏭 Bốn nhà máy | Toàn bộ nhóm nghiên cứu | Bảng điều khiển phòng giám sát 2×2 |

## Việc làm trong từng thẻ
0. **Bàn thí nghiệm** — thử di chuyển bằng nút và thanh trước; hoàn thành bài 'Thử làm' thì đèn xanh
1. **Điền chỗ trống Python (chỉ dùng Colab)** — chỉ điền vào chỗ `___①` rồi chạy. Có gợi ý, đáp án, code đáp án và kết quả chạy thực tế (GIF)
2. **Bảng điều khiển bằng prompt** — prompt để dán vào AI và nhận về bảng điều khiển là một tệp HTML. Kết quả ví dụ ở `dashboards/`
3. **Code Python bằng prompt** — nhận code trực quan hóa từ AI và kiểm tra bằng bảng kiểm

## Hình
Ảnh bìa (`img/cover.jpg`), ảnh bìa thay thế, ảnh thu nhỏ và 11 ảnh cảnh (`assets/scenes/card_NN.webp`), mỗi thẻ một tấm, được làm bằng Genspark. Prompt nằm trong [`docs/COVER.md`](docs/COVER.md). Lời thoại điền vào bong bóng trống của ảnh cảnh được chỉnh trong `SCN` của `build/template.html`.

## Tài liệu nhân vật
Sử dụng bảy loại tài liệu từ [Thư viện biểu cảm nhân vật phòng thí nghiệm ruồi giấm](https://adminmrobo.github.io/fruitfly-lab-expressions/) (biểu cảm · khung động tác · thiết lập 3D · kiểu tóc · trang phục nhà máy và động tác · tranh cảnh loạt phim · DB nhân vật). Có thể xem ở phần 'Album thành viên nhóm nghiên cứu' bên dưới trang. Bí mật X1~X3 lần này lần đầu tiên nói mà không có tên.

## Tự làm lại
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Nội dung thẻ · code · prompt: `build/cards.py` (`⟦đáp⟧` trong code = chỗ trống)
- Động cơ bàn thí nghiệm: `build/lab.js` · khung trang: `build/template.html` · khung ví dụ bảng điều khiển: `build/template_dash.html`

10 thẻ được viết lại theo bối cảnh nhà máy, tham khảo cấu trúc thẻ của "Animation with Matplotlib" của @eeanimation. Các con số nhà máy đều là giá trị bịa ra để luyện tập.

---
Viết bởi Ahn Sangsun (Giám đốc điều hành M-Robo) · sangsun.ahn@gmail.com · © 2026 All rights reserved.
AbaBot là nhân vật của phòng nghiên cứu; lời thoại trong truyện chỉ là ví von, không phải khuyến nghị đầu tư.

---

<a id="ru"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Движущаяся фабрика

**Анимация matplotlib: 10 карточек + итоговая работа — примеры четырёх фабрик, девять членов лаборатории объясняют по одной карточке**

Сайт: https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html

Это книжка на одной странице, в которой вы оживляете экраны четырёх фабрик — умной фабрики, цементного процесса, сортировки рыбы и умного производства — и учитесь `FuncAnimation`. Написано просто, с обращением на «ты», трудные слова объяснены в каждой карточке.

## Язык

Серия доступна на корейском оригинале и на шести переводах.

- Как выбрать: в меню вверху страницы — окошко 🌐 Язык, или значок 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, откроется перевод на этом языке. Если вы зашли по адресу перевода — откроется он же.
- Можно добавить `?lang=en` к адресу, чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Состав карточек

| # | Оригинал | Фабрика | Учитель | Чему учимся |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Умная фабрика | Доктор | Анимация = немного менять картинку и перерисовывать (датчик вибрации · перелистыватель причёски) |
| 2 | 02/10 | 🔥 Цементный процесс | Ассистент Хару | Figure · Axes · Line2D (температура печи) |
| 3 | 03/10 | 🔥 Цементный процесс | Исследователь-дрозофила | update и set_ydata (перемещение горячего места) |
| 4 | 04/10 | 📊 Умное производство | АбаБот | FuncAnimation · interval · удержание ani (линия упаковки) |
| 5 | 05/10 | 🤖 Умная фабрика | Стажёрка Сия | fps · бесшовный повтор (мотор роботизированной руки) |
| 6 | 06/10 | 🐟 Сортировка рыбы | Стажёрка Моа | Точка и хвост (линия сортировки рыбы) |
| 7 | 07/10 | 🐟 Сортировка рыбы | Секрет X1 | Линии и буквы вместе · blit (весы сортировки) |
| 8 | 08/10 | 🔥 Цементный процесс | Секрет X2 | Цветовые карты · vmin/vmax (тепловизор печи) |
| 9 | 09/10 | 📊 Умное производство | Секрет X3 | Сохранение в GIF·MP4 (суточный отчёт) |
| 10 | 10/10 | 🏭 Четыре фабрики | все члены лаборатории | Диагностика пяти ошибок |
| 11 | Итог | 🏭 Четыре фабрики | все члены лаборатории | Дашборд диспетчерской 2×2 |

## Что делаем в каждой карточке
0. **Стенд** — сначала двигаете кнопки и ползунки, выполнив задание «Попробуйте», загорается зелёный огонёк
1. **Заполнить пропуски в Python (только Colab)** — заполните `___①` и запустите. Подсказки, ответ, правильный код и результат реального запуска (GIF)
2. **Дашборд по промпту** — промпт, который при вставке в ИИ даёт дашборд из одного HTML-файла. Пример результата — в `dashboards/`
3. **Python-код по промпту** — получите код визуализации от ИИ и проверьте по чек-листу

## Рисунок
Обложка (`img/cover.jpg`), запасная обложка и миниатюры, а также 11 сюжетных картинок (по одной на карточку, `assets/scenes/card_NN.webp`) сделаны в Genspark. Промпты — в [`docs/COVER.md`](docs/COVER.md). Текст в пустых облачках сюжетных картинок правится в `SCN` в `build/template.html`.

## Материалы персонажей
Используются семь материалов из [библиотеки выражений персонажей лаборатории дрозофил](https://adminmrobo.github.io/fruitfly-lab-expressions/) (выражения · кадры движения · 3D-настройка · причёски · костюмы и позы · сюжетные сцены · база персонажей). Их можно просмотреть в «Альбоме членов лаборатории» внизу страницы. Секреты X1–X3 в этом выпуске впервые говорят, хотя без имён.

## Как пересобрать
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Содержание карточек, код, промпты: `build/cards.py` (в коде `⟦ответ⟧` = пропуск)
- Движок стенда: `build/lab.js` · шаблон страницы: `build/template.html` · шаблон примера дашборда: `build/template_dash.html`

10 карточек написаны заново на примерах фабрик по структуре «Animation with Matplotlib» @eeanimation. Цифры фабрик придуманы для тренировки.

---
Автор · Ан Сансун (генеральный директор M-Robo) · sangsun.ahn@gmail.com · © 2026 All rights reserved.
АбаБот — персонаж лаборатории, его реплики в сюжете — метафора, а не инвестиционная рекомендация.

---

<a id="en"></a>

# The Moving Factory Dashboard

**matplotlib animation cards 10 + capstone exercise — your factory case, nine lab members each explain one card**

Site: https://adminmrobo.github.io/moving_factory_dashboard/index.en.html

This is a one-page book that teaches `FuncAnimation` by making the screens of four factories move: a smart factory, a cement process, fish sorting, and smart manufacturing. It is written in a friendly tone so middle schoolers can follow, and hard words are explained on every card.

## Language

This series can be read in the Korean original and six foreign-language editions.

- How to choose: pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: on your first visit to the Korean page, if your browser language is supported, it moves you to that language edition. If you enter through a translated address, it opens as is.
- Add `?lang=en` (or similar) at the end of the address to open that language directly.
- Language edition files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Card structure

| # | Original | Factory | Teacher | What you learn |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Smart factory | Doctor | Animation = redrawing with small changes (vibration sensor · hair flipbook) |
| 2 | 02/10 | 🔥 Cement process | Assistant Haru | Figure · Axes · Line2D (kiln temperature) |
| 3 | 03/10 | 🔥 Cement process | Fruit Fly Researcher | update and set_ydata (moving the hot spot) |
| 4 | 04/10 | 📊 Smart manufacturing | AbaBot | FuncAnimation · interval · holding ani (packing line) |
| 5 | 05/10 | 🤖 Smart factory | Intern Sia | fps · seamless repetition (robot arm motor) |
| 6 | 06/10 | 🐟 Fish sorting | Intern Moa | Dot and tail (fish sorting line) |
| 7 | 07/10 | 🐟 Fish sorting | Secret X1 | Lines and letters together · blit (grade scale) |
| 8 | 08/10 | 🔥 Cement process | Secret X2 | Color map · vmin/vmax (kiln thermal image) |
| 9 | 09/10 | 📊 Smart manufacturing | Secret X3 | GIF·MP4 saving (production report) |
| 10 | 10/10 | 🏭 Four factories | All members | Diagnosing five faults |
| 11 | Final | 🏭 Four factories | All members | 2×2 control room dashboard |

## What each card does
0. **Lab bench** — move the buttons and bars first; finish the 'Try it' task and get a green light
1. **Fill in the Python blanks (Colab only)** — fill only the `___①` spots and run. Hints · answers · answer code · actual run result (GIF)
2. **Dashboard with a prompt** — a prompt that, pasted into an AI, produces a single-HTML-file dashboard. Example results are in `dashboards/`
3. **Python code with a prompt** — get visualization code from an AI and check it with a checklist

## Figure
The cover (`img/cover.jpg`), the alternate cover, the thumbnail, and the 11 scene pictures (`assets/scenes/card_NN.webp`), one per card, were made with Genspark. The prompts are in [`docs/COVER.md`](docs/COVER.md). The lines in the scene pictures' empty speech bubbles are edited in `SCN` in `build/template.html`.

## Character material
Uses seven kinds of material from the [Fruit Fly Lab character expression library](https://adminmrobo.github.io/fruitfly-lab-expressions/) (expressions · action frames · 3D settings · hair arrangements · factory outfits and actions · series scenes · character DB). You can see them together in the 'Lab member album' at the bottom of the page. Secret X1~X3 speak for the first time in this episode, still without names.

## How to rebuild
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Card content, code, prompts: `build/cards.py` (`⟦answer⟧` in the code = blank)
- Lab bench engine: `build/lab.js` · page template: `build/template.html` · dashboard example template: `build/template_dash.html`

The 10 cards are newly written with factory cases, referring to the card structure of @eeanimation's "Animation with Matplotlib". All factory numbers are made-up values for practice.

---
Written by Ahn Sang-Sun (CEO, M-Robo Inc.) · sangsun.ahn@gmail.com · © 2026 All rights reserved.
AbaBot is a lab character, and its lines in the story are metaphors only, not investment advice.

---

<a id="zh"></a>

# 动态工厂仪表盘

**matplotlib 动画卡片 10 张 + 综合实习 —— 以四家工厂为例，研究室九位成员各讲一张**

网站：https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html

这是一本单页的小书，让智能工厂、水泥工艺、鱼类分拣、智能制造四家工厂的画面动起来，并借此学习 `FuncAnimation`。为了连初中生也能跟着读，采用亲切的口语体，难词在每张卡片里都有解释。

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，如果浏览器语言是支持的语言，就会切换到对应语言版本。通过译文地址进入时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接打开 |
|---|---|---|
| 한국어 | `index.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## 卡片结构

| # | 原版 | 工厂 | 讲解人 | 学习内容 |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 智能工厂 | 博士 | 动画 = 慢慢修改后重画（振动传感器 · 发型翻页） |
| 2 | 02/10 | 🔥 水泥工艺 | 助手小夏 | Figure · Axes · Line2D（窑炉温度） |
| 3 | 03/10 | 🔥 水泥工艺 | 果蝇研究员 | update 与 set_ydata（热点移动） |
| 4 | 04/10 | 📊 智能制造 | 算盘宝 | FuncAnimation · interval · 接住 ani（包装线） |
| 5 | 05/10 | 🤖 智能工厂 | 实习生西娅 | fps · 无缝循环（机器人手臂电机） |
| 6 | 06/10 | 🐟 鱼类分拣 | 实习生茉雅 | 点与尾巴（鱼类分拣线） |
| 7 | 07/10 | 🐟 鱼类分拣 | 未公开 X1 | 线条与文字一起 · blit（等级秤） |
| 8 | 08/10 | 🔥 水泥工艺 | 未公开 X2 | 色图 · vmin/vmax（窑炉热成像） |
| 9 | 09/10 | 📊 智能制造 | 未公开 X3 | GIF·MP4 保存（生产日报） |
| 10 | 10/10 | 🏭 四家工厂 | 全体成员 | 五种故障诊断 |
| 11 | 综合 | 🏭 四家工厂 | 全体成员 | 2×2 中控室仪表盘 |

## 每张卡片做什么
0. **实验台** —— 先用按钮和滑杆动一动，完成'动手试试'任务即可变绿灯
1. **Python 填空（仅限 Colab）** —— 只填 `___①` 处并运行。提供提示、答案、参考代码和实际运行结果（GIF）
2. **用提示词做仪表盘** —— 粘贴到 AI 即可得到一个 HTML 文件的仪表盘提示词。示例结果在 `dashboards/`
3. **用提示词写 Python 代码** —— 请 AI 写可视化代码，并用检查表核对

## 图
封面（`img/cover.jpg`）、替代封面、缩略图，以及每张卡片各一张的场景图 11 张（`assets/scenes/card_NN.webp`）都是用 Genspark 制作的。提示词见 [`docs/COVER.md`](docs/COVER.md)。场景图空白对话框里的台词，在 `build/template.html` 的 `SCN` 中修改。

## 角色资料
使用了[果蝇实验室角色表情库](https://adminmrobo.github.io/fruitfly-lab-expressions/)的七类资料（表情 · 动作帧 · 3D 设定 · 发型造型 · 工厂服装与动作 · 系列场景 · 角色数据库）。可在页面底部的'研究室成员相册'中查看。未公开 X1~X3 在本篇中首次不记名地开口说话。

## 重新生成
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- 卡片内容、代码、提示词：`build/cards.py`（代码中的 `⟦答⟧` = 填空处）
- 实验台引擎：`build/lab.js` · 页面模板：`build/template.html` · 仪表盘示例模板：`build/template_dash.html`

10 张卡片参考了 @eeanimation 的「Animation with Matplotlib」卡片结构，并以工厂案例重新撰写。工厂数字均为练习用虚构值。

---
文字 · 安尚善（(株)M-Robo 代表）· sangsun.ahn@gmail.com · © 2026 All rights reserved.
算盘宝是研究室角色，剧中台词只是比喻，不构成投资建议。

---

<a id="ja"></a>

# 動く工場ダッシュボード

**matplotlib アニメーションのカード10枚＋総合実習 — 4つの工場の事例、研究室の仲間9人が1枚ずつ説明します**

サイト: https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html

スマートファクトリー・セメント工程・魚選別・スマート製造、4つの工場の画面を動かしながら `FuncAnimation` を学ぶ1ページの本です。中学生でもついてこられるように「です・ます調」で書き、難しい言葉はカードごとに解説しています。

## 言語

このシリーズは、韓国語の原本と外国語版6種で読めます。

- 選び方：画面上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて来たとき、ブラウザの言語が対応言語であれば、その言語版に移ります。翻訳版のアドレスから入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版ファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## カードの構成

| # | 原本 | 工場 | 先生 | 学ぶこと |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 スマートファクトリー | 博士 | アニメーション＝少しずつ描き直すこと（振動センサー・ヘアのパラパラ漫画） |
| 2 | 02/10 | 🔥 セメント工程 | 助手ハル | Figure・Axes・Line2D（キルンの温度） |
| 3 | 03/10 | 🔥 セメント工程 | ショウジョウバエ研究員 | update と set_ydata（熱い場所の移動） |
| 4 | 04/10 | 📊 スマート製造 | 球算ボット | FuncAnimation・interval・ani を掴む（梱包ライン） |
| 5 | 05/10 | 🤖 スマートファクトリー | インターンのシア | fps・途切れない繰り返し（ロボットアームのモーター） |
| 6 | 06/10 | 🐟 魚選別 | インターンのモア | 点としっぽ（魚の選別ライン） |
| 7 | 07/10 | 🐟 魚選別 | 未公開X1 | 線と文字をいっしょに・blit（等級の秤） |
| 8 | 08/10 | 🔥 セメント工程 | 未公開X2 | 色の地図・vmin/vmax（かまの熱画像） |
| 9 | 09/10 | 📊 スマート製造 | 未公開X3 | GIF・MP4 保存（生産日報） |
| 10 | 10/10 | 🏭 4つの工場 | 仲間全員 | 故障5種の診断 |
| 11 | 総合 | 🏭 4つの工場 | 仲間全員 | 2×2 管制室ダッシュボード |

## カードごとにやること
0. **実験台** — ボタンやバーで先に動かしてみて、「やってみよう」の課題をクリアすると青信号
1. **Pythonの穴埋め（Colab 専用）** — `___①` の場所だけ埋めて実行。ヒント・答え・正解コード・実際の実行結果（GIF）
2. **プロンプトでダッシュボード** — AIに貼り付けると HTML ファイル1つのダッシュボードが出てくるプロンプト。例の結果は `dashboards/` に
3. **プロンプトでPythonコード** — AIに可視化コードをもらい、チェック表で確認

## 図
表紙（`img/cover.jpg`）・代替の表紙・サムネイルと、カードごとに1枚ずつ付く場面絵11枚（`assets/scenes/card_NN.webp`）は Genspark で作りました。プロンプトは [`docs/COVER.md`](docs/COVER.md) にあります。場面絵の空の吹き出しに入るセリフは `build/template.html` の `SCN` で直します。

## キャラクター資料
[ショウジョウバエ研究室のキャラクター表情ライブラリ](https://adminmrobo.github.io/fruitfly-lab-expressions/)の7種類の資料（表情・動作フレーム・3D設定・ヘアアレンジ・工場の服装と動作・シリーズの場面絵・キャラクターDB）を使っています。ページ下の「研究室の仲間のアルバム」で見られます。未公開X1〜X3 は今回初めて名前のないまま話します。

## 作り直し方
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- カードの内容・コード・プロンプト：`build/cards.py`（コード中の `⟦答⟧` ＝ 空欄）
- 実験台のエンジン：`build/lab.js` · ページの枠：`build/template.html` · ダッシュボード例の枠：`build/template_dash.html`

カード10枚は @eeanimation の「Animation with Matplotlib」のカード構成を参考に、工場の事例で新たに書き直しました。工場の数字はすべて練習用に作った値です。

---
文・安相善（(株)M-Robo 代表）· sangsun.ahn@gmail.com · © 2026 All rights reserved.
球算ボットは研究室のキャラクターで、劇中のセリフは比喩であり、投資の勧誘ではありません。

---

<a id="uz"></a>

# Harakatlanuvchi zavod boshqaruv paneli

**matplotlib animatsiyasi bo‘yicha 10 karta + yakuniy mashq — to‘rt zavod misolida, tadqiqot xonasining to‘qqiz a’zosi har birini tushuntiradi**

Sayt: https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html

Aqlli fabrika, sement jarayoni, baliq saralash va aqlli ishlab chiqarish — to‘rt zavodning ekranini harakatlantirib, `FuncAnimation` ni o‘rganadigan bir sahifalik kitob. O‘rta maktab o‘quvchisi ham qila olsin deb, «-ing» shaklida yozilgan; qiyin so‘zlar har kartada izohlangan.

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilidagi nusxada o‘qish mumkin.

- Tanlash: sahifa yuqorisidagi menyudagi 🌐 til tanlovi yoki o‘ng pastdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreys sahifasiga birinchi kirganda, brauzer tili qo‘llab-quvvatlansa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili orqali kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.til-kodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Karta tuzilmasi

| # | Asl karta | Zavod | O‘qituvchi | Nimani o‘rganasiz |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Aqlli fabrika | Doktor | Animatsiya = asta-sekin qayta chizish (tebranish sensori · soch flipbuki) |
| 2 | 02/10 | 🔥 Sement jarayoni | Yordamchi Haru | Figure · Axes · Line2D (pech harorati) |
| 3 | 03/10 | 🔥 Sement jarayoni | Meva pashshasi tadqiqotchisi | update va set_ydata (issiq joyning siljishi) |
| 4 | 04/10 | 📊 Aqlli ishlab chiqarish | AbaBot | FuncAnimation · interval · ani ni ushlab turish (o‘rash liniyasi) |
| 5 | 05/10 | 🤖 Aqlli fabrika | Stajyor Sia | fps · uzluksiz takror (robot qo‘l motori) |
| 6 | 06/10 | 🐟 Baliq saralash | Stajyor Moa | Nuqta va dum (baliq saralash liniyasi) |
| 7 | 07/10 | 🐟 Baliq saralash | Noma’lum X1 | Chiziq va matn birga · blit (daraja tarozisi) |
| 8 | 08/10 | 🔥 Sement jarayoni | Noma’lum X2 | Rang xaritasi · vmin/vmax (pech issiqlik rasmi) |
| 9 | 09/10 | 📊 Aqlli ishlab chiqarish | Noma’lum X3 | GIF·MP4 saqlash (ishlab chiqarish hisoboti) |
| 10 | 10/10 | 🏭 To‘rt zavod | Tadqiqot xonasining hammasi | Besh nosozlikni tashxislash |
| 11 | Yakuniy | 🏭 To‘rt zavod | Tadqiqot xonasining hammasi | 2×2 nazorat xonasi paneli |

## Har kartada nima qilinadi
0. **Tajriba stoli** — tugma va tayoqcha bilan avval harakatlantirib ko‘ring; 'Sinab ko‘ring' vazifasini bajarsangiz yashil chiroq yonadi
1. **Python bo‘sh joylarni to‘ldirish (faqat Colab)** — faqat `___①` joylarni to‘ldirib ijro eting. Maslahat, javob, javob kodi va haqiqiy ijro natijasi (GIF)
2. **So‘rov bilan boshqaruv paneli** — AI ga joylasangiz, bitta HTML faylli boshqaruv paneli chiqadigan so‘rov. Namunaviy natija `dashboards/` da
3. **So‘rov bilan Python kodi** — AI dan vizualizatsiya kodini oling va tekshiruv ro‘yxati bilan tekshiring

## Rasm
Muqova (`img/cover.jpg`), zaxira muqova va kichik rasmlar hamda har kartaga bittadan qo‘yilgan 11 ta sahna rasmi (`assets/scenes/card_NN.webp`) Genspark yordamida yaratilgan. So‘rovlar [`docs/COVER.md`](docs/COVER.md) da. Sahna rasmidagi bo‘sh nutq pufakchasidagi matn `build/template.html` dagi `SCN` da tahrirlanadi.

## Personaj materiallari
[Meva pashshasi tadqiqot xonasi personaj ifodalari kutubxonasi](https://adminmrobo.github.io/fruitfly-lab-expressions/) dan yetti tur material (ifoda · harakat kadrlari · 3D sozlama · soch turmagi · zavod kiyimi va harakati · seriya sahnasi · personaj ma’lumotlar bazasi) ishlatiladi. Sahifa pastidagi 'Tadqiqot xonasi albomi' da ko‘rish mumkin. Noma’lum X1~X3 bu qismda ilk bor nomsiz gapiradi.

## Qayta yaratish
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Karta matni, kod va so‘rovlar: `build/cards.py` (kodda `⟦javob⟧` = bo‘sh joy)
- Tajriba stoli dvigateli: `build/lab.js` · sahifa shabloni: `build/template.html` · boshqaruv paneli namunasi shabloni: `build/template_dash.html`

10 karta @eeanimation ning «Animation with Matplotlib» karta tuzilmasidan ilhomlanib, zavod misolida yangidan yozilgan. Zavod raqamlari hammasi mashq uchun o‘ylab topilgan.

---
Muallif — Ahn Sang-Sun (M-Robo kompaniyasi rahbari) · sangsun.ahn@gmail.com · © 2026 Barcha huquqlar himoyalangan.
AbaBot — tadqiqot xonasi personaji; sahnadagi gaplar faqat o‘xshatish, investitsiya tavsiyasi emas.

---

<a id="ru"></a>

# Движущаяся фабрика

**Анимация matplotlib: 10 карточек + итоговая работа — примеры четырёх фабрик, девять членов лаборатории объясняют по одной карточке**

Сайт: https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html

Это книжка на одной странице, в которой вы оживляете экраны четырёх фабрик — умной фабрики, цементного процесса, сортировки рыбы и умного производства — и учитесь `FuncAnimation`. Написано просто, с обращением на «ты», трудные слова объяснены в каждой карточке.

## Язык

Серия доступна на корейском оригинале и на шести переводах.

- Как выбрать: в меню вверху страницы — окошко 🌐 Язык, или значок 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, откроется перевод на этом языке. Если вы зашли по адресу перевода — откроется он же.
- Можно добавить `?lang=en` к адресу, чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Состав карточек

| # | Оригинал | Фабрика | Учитель | Чему учимся |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Умная фабрика | Доктор | Анимация = немного менять картинку и перерисовывать (датчик вибрации · перелистыватель причёски) |
| 2 | 02/10 | 🔥 Цементный процесс | Ассистент Хару | Figure · Axes · Line2D (температура печи) |
| 3 | 03/10 | 🔥 Цементный процесс | Исследователь-дрозофила | update и set_ydata (перемещение горячего места) |
| 4 | 04/10 | 📊 Умное производство | АбаБот | FuncAnimation · interval · удержание ani (линия упаковки) |
| 5 | 05/10 | 🤖 Умная фабрика | Стажёрка Сия | fps · бесшовный повтор (мотор роботизированной руки) |
| 6 | 06/10 | 🐟 Сортировка рыбы | Стажёрка Моа | Точка и хвост (линия сортировки рыбы) |
| 7 | 07/10 | 🐟 Сортировка рыбы | Секрет X1 | Линии и буквы вместе · blit (весы сортировки) |
| 8 | 08/10 | 🔥 Цементный процесс | Секрет X2 | Цветовые карты · vmin/vmax (тепловизор печи) |
| 9 | 09/10 | 📊 Умное производство | Секрет X3 | Сохранение в GIF·MP4 (суточный отчёт) |
| 10 | 10/10 | 🏭 Четыре фабрики | все члены лаборатории | Диагностика пяти ошибок |
| 11 | Итог | 🏭 Четыре фабрики | все члены лаборатории | Дашборд диспетчерской 2×2 |

## Что делаем в каждой карточке
0. **Стенд** — сначала двигаете кнопки и ползунки, выполнив задание «Попробуйте», загорается зелёный огонёк
1. **Заполнить пропуски в Python (только Colab)** — заполните `___①` и запустите. Подсказки, ответ, правильный код и результат реального запуска (GIF)
2. **Дашборд по промпту** — промпт, который при вставке в ИИ даёт дашборд из одного HTML-файла. Пример результата — в `dashboards/`
3. **Python-код по промпту** — получите код визуализации от ИИ и проверьте по чек-листу

## Рисунок
Обложка (`img/cover.jpg`), запасная обложка и миниатюры, а также 11 сюжетных картинок (по одной на карточку, `assets/scenes/card_NN.webp`) сделаны в Genspark. Промпты — в [`docs/COVER.md`](docs/COVER.md). Текст в пустых облачках сюжетных картинок правится в `SCN` в `build/template.html`.

## Материалы персонажей
Используются семь материалов из [библиотеки выражений персонажей лаборатории дрозофил](https://adminmrobo.github.io/fruitfly-lab-expressions/) (выражения · кадры движения · 3D-настройка · причёски · костюмы и позы · сюжетные сцены · база персонажей). Их можно просмотреть в «Альбоме членов лаборатории» внизу страницы. Секреты X1–X3 в этом выпуске впервые говорят, хотя без имён.

## Как пересобрать
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Содержание карточек, код, промпты: `build/cards.py` (в коде `⟦ответ⟧` = пропуск)
- Движок стенда: `build/lab.js` · шаблон страницы: `build/template.html` · шаблон примера дашборда: `build/template_dash.html`

10 карточек написаны заново на примерах фабрик по структуре «Animation with Matplotlib» @eeanimation. Цифры фабрик придуманы для тренировки.

---
Автор · Ан Сансун (генеральный директор M-Robo) · sangsun.ahn@gmail.com · © 2026 All rights reserved.
АбаБот — персонаж лаборатории, его реплики в сюжете — метафора, а не инвестиционная рекомендация.

---

<a id="vi"></a>

# Bảng điều khiển nhà máy chuyển động

**Thẻ hoạt ảnh matplotlib 10 tấm + bài tập tổng hợp — qua bốn nhà máy, chín thành viên nhóm nghiên cứu giải thích từng thẻ**

Trang web: https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html

Đây là một trang sách giúp bạn làm cho màn hình nhà máy chuyển động và học `FuncAnimation` qua bốn nhà máy: nhà máy thông minh, công đoạn xi măng, phân loại cá, sản xuất thông minh. Viết theo giọng thân thiện để học sinh cấp hai cũng làm theo được, và các từ khó được giải thích trong từng thẻ.

## Ngôn ngữ

Bộ sách này có bản tiếng Hàn gốc và sáu bản dịch ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc thẻ

| # | Thẻ gốc | Nhà máy | Giáo viên | Học gì |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Nhà máy thông minh | Tiến sĩ | Hoạt ảnh = vẽ lại từng chút một (cảm biến rung · flipbook tóc) |
| 2 | 02/10 | 🔥 Công đoạn xi măng | Trợ lý Haru | Figure · Axes · Line2D (nhiệt độ lò nung) |
| 3 | 03/10 | 🔥 Công đoạn xi măng | Nhà nghiên cứu Ruồi giấm | update và set_ydata (di chuyển vị trí nóng) |
| 4 | 04/10 | 📊 Sản xuất thông minh | AbaBot | FuncAnimation · interval · giữ ani (dây chuyền đóng gói) |
| 5 | 05/10 | 🤖 Nhà máy thông minh | Thực tập sinh Sia | fps · lặp liền mạch (motor cánh tay robot) |
| 6 | 06/10 | 🐟 Phân loại cá | Thực tập sinh Moa | Điểm và đuôi (dây chuyền phân loại cá) |
| 7 | 07/10 | 🐟 Phân loại cá | Bí mật X1 | Đường và chữ cùng nhau · blit (cân phân hạng) |
| 8 | 08/10 | 🔥 Công đoạn xi măng | Bí mật X2 | Bản đồ màu · vmin/vmax (nhiệt lò nung) |
| 9 | 09/10 | 📊 Sản xuất thông minh | Bí mật X3 | Lưu GIF·MP4 (nhật ký sản xuất) |
| 10 | 10/10 | 🏭 Bốn nhà máy | Toàn bộ nhóm nghiên cứu | Chẩn đoán năm lỗi |
| 11 | Tổng hợp | 🏭 Bốn nhà máy | Toàn bộ nhóm nghiên cứu | Bảng điều khiển phòng giám sát 2×2 |

## Việc làm trong từng thẻ
0. **Bàn thí nghiệm** — thử di chuyển bằng nút và thanh trước; hoàn thành bài 'Thử làm' thì đèn xanh
1. **Điền chỗ trống Python (chỉ dùng Colab)** — chỉ điền vào chỗ `___①` rồi chạy. Có gợi ý, đáp án, code đáp án và kết quả chạy thực tế (GIF)
2. **Bảng điều khiển bằng prompt** — prompt để dán vào AI và nhận về bảng điều khiển là một tệp HTML. Kết quả ví dụ ở `dashboards/`
3. **Code Python bằng prompt** — nhận code trực quan hóa từ AI và kiểm tra bằng bảng kiểm

## Hình
Ảnh bìa (`img/cover.jpg`), ảnh bìa thay thế, ảnh thu nhỏ và 11 ảnh cảnh (`assets/scenes/card_NN.webp`), mỗi thẻ một tấm, được làm bằng Genspark. Prompt nằm trong [`docs/COVER.md`](docs/COVER.md). Lời thoại điền vào bong bóng trống của ảnh cảnh được chỉnh trong `SCN` của `build/template.html`.

## Tài liệu nhân vật
Sử dụng bảy loại tài liệu từ [Thư viện biểu cảm nhân vật phòng thí nghiệm ruồi giấm](https://adminmrobo.github.io/fruitfly-lab-expressions/) (biểu cảm · khung động tác · thiết lập 3D · kiểu tóc · trang phục nhà máy và động tác · tranh cảnh loạt phim · DB nhân vật). Có thể xem ở phần 'Album thành viên nhóm nghiên cứu' bên dưới trang. Bí mật X1~X3 lần này lần đầu tiên nói mà không có tên.

## Tự làm lại
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Nội dung thẻ · code · prompt: `build/cards.py` (`⟦đáp⟧` trong code = chỗ trống)
- Động cơ bàn thí nghiệm: `build/lab.js` · khung trang: `build/template.html` · khung ví dụ bảng điều khiển: `build/template_dash.html`

10 thẻ được viết lại theo bối cảnh nhà máy, tham khảo cấu trúc thẻ của "Animation with Matplotlib" của @eeanimation. Các con số nhà máy đều là giá trị bịa ra để luyện tập.

---
Viết bởi Ahn Sangsun (Giám đốc điều hành M-Robo) · sangsun.ahn@gmail.com · © 2026 All rights reserved.
AbaBot là nhân vật của phòng nghiên cứu; lời thoại trong truyện chỉ là ví von, không phải khuyến nghị đầu tư.

---

<a id="vi"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Bảng điều khiển nhà máy chuyển động

**Thẻ hoạt ảnh matplotlib 10 tấm + bài tập tổng hợp — qua bốn nhà máy, chín thành viên nhóm nghiên cứu giải thích từng thẻ**

Trang web: https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html

Đây là một trang sách giúp bạn làm cho màn hình nhà máy chuyển động và học `FuncAnimation` qua bốn nhà máy: nhà máy thông minh, công đoạn xi măng, phân loại cá, sản xuất thông minh. Viết theo giọng thân thiện để học sinh cấp hai cũng làm theo được, và các từ khó được giải thích trong từng thẻ.

## Ngôn ngữ

Bộ sách này có bản tiếng Hàn gốc và sáu bản dịch ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc thẻ

| # | Thẻ gốc | Nhà máy | Giáo viên | Học gì |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Nhà máy thông minh | Tiến sĩ | Hoạt ảnh = vẽ lại từng chút một (cảm biến rung · flipbook tóc) |
| 2 | 02/10 | 🔥 Công đoạn xi măng | Trợ lý Haru | Figure · Axes · Line2D (nhiệt độ lò nung) |
| 3 | 03/10 | 🔥 Công đoạn xi măng | Nhà nghiên cứu Ruồi giấm | update và set_ydata (di chuyển vị trí nóng) |
| 4 | 04/10 | 📊 Sản xuất thông minh | AbaBot | FuncAnimation · interval · giữ ani (dây chuyền đóng gói) |
| 5 | 05/10 | 🤖 Nhà máy thông minh | Thực tập sinh Sia | fps · lặp liền mạch (motor cánh tay robot) |
| 6 | 06/10 | 🐟 Phân loại cá | Thực tập sinh Moa | Điểm và đuôi (dây chuyền phân loại cá) |
| 7 | 07/10 | 🐟 Phân loại cá | Bí mật X1 | Đường và chữ cùng nhau · blit (cân phân hạng) |
| 8 | 08/10 | 🔥 Công đoạn xi măng | Bí mật X2 | Bản đồ màu · vmin/vmax (nhiệt lò nung) |
| 9 | 09/10 | 📊 Sản xuất thông minh | Bí mật X3 | Lưu GIF·MP4 (nhật ký sản xuất) |
| 10 | 10/10 | 🏭 Bốn nhà máy | Toàn bộ nhóm nghiên cứu | Chẩn đoán năm lỗi |
| 11 | Tổng hợp | 🏭 Bốn nhà máy | Toàn bộ nhóm nghiên cứu | Bảng điều khiển phòng giám sát 2×2 |

## Việc làm trong từng thẻ
0. **Bàn thí nghiệm** — thử di chuyển bằng nút và thanh trước; hoàn thành bài 'Thử làm' thì đèn xanh
1. **Điền chỗ trống Python (chỉ dùng Colab)** — chỉ điền vào chỗ `___①` rồi chạy. Có gợi ý, đáp án, code đáp án và kết quả chạy thực tế (GIF)
2. **Bảng điều khiển bằng prompt** — prompt để dán vào AI và nhận về bảng điều khiển là một tệp HTML. Kết quả ví dụ ở `dashboards/`
3. **Code Python bằng prompt** — nhận code trực quan hóa từ AI và kiểm tra bằng bảng kiểm

## Hình
Ảnh bìa (`img/cover.jpg`), ảnh bìa thay thế, ảnh thu nhỏ và 11 ảnh cảnh (`assets/scenes/card_NN.webp`), mỗi thẻ một tấm, được làm bằng Genspark. Prompt nằm trong [`docs/COVER.md`](docs/COVER.md). Lời thoại điền vào bong bóng trống của ảnh cảnh được chỉnh trong `SCN` của `build/template.html`.

## Tài liệu nhân vật
Sử dụng bảy loại tài liệu từ [Thư viện biểu cảm nhân vật phòng thí nghiệm ruồi giấm](https://adminmrobo.github.io/fruitfly-lab-expressions/) (biểu cảm · khung động tác · thiết lập 3D · kiểu tóc · trang phục nhà máy và động tác · tranh cảnh loạt phim · DB nhân vật). Có thể xem ở phần 'Album thành viên nhóm nghiên cứu' bên dưới trang. Bí mật X1~X3 lần này lần đầu tiên nói mà không có tên.

## Tự làm lại
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Nội dung thẻ · code · prompt: `build/cards.py` (`⟦đáp⟧` trong code = chỗ trống)
- Động cơ bàn thí nghiệm: `build/lab.js` · khung trang: `build/template.html` · khung ví dụ bảng điều khiển: `build/template_dash.html`

10 thẻ được viết lại theo bối cảnh nhà máy, tham khảo cấu trúc thẻ của "Animation with Matplotlib" của @eeanimation. Các con số nhà máy đều là giá trị bịa ra để luyện tập.

---
Viết bởi Ahn Sangsun (Giám đốc điều hành M-Robo) · sangsun.ahn@gmail.com · © 2026 All rights reserved.
AbaBot là nhân vật của phòng nghiên cứu; lời thoại trong truyện chỉ là ví von, không phải khuyến nghị đầu tư.

---

<a id="en"></a>

# The Moving Factory Dashboard

**matplotlib animation cards 10 + capstone exercise — your factory case, nine lab members each explain one card**

Site: https://adminmrobo.github.io/moving_factory_dashboard/index.en.html

This is a one-page book that teaches `FuncAnimation` by making the screens of four factories move: a smart factory, a cement process, fish sorting, and smart manufacturing. It is written in a friendly tone so middle schoolers can follow, and hard words are explained on every card.

## Language

This series can be read in the Korean original and six foreign-language editions.

- How to choose: pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: on your first visit to the Korean page, if your browser language is supported, it moves you to that language edition. If you enter through a translated address, it opens as is.
- Add `?lang=en` (or similar) at the end of the address to open that language directly.
- Language edition files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Card structure

| # | Original | Factory | Teacher | What you learn |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Smart factory | Doctor | Animation = redrawing with small changes (vibration sensor · hair flipbook) |
| 2 | 02/10 | 🔥 Cement process | Assistant Haru | Figure · Axes · Line2D (kiln temperature) |
| 3 | 03/10 | 🔥 Cement process | Fruit Fly Researcher | update and set_ydata (moving the hot spot) |
| 4 | 04/10 | 📊 Smart manufacturing | AbaBot | FuncAnimation · interval · holding ani (packing line) |
| 5 | 05/10 | 🤖 Smart factory | Intern Sia | fps · seamless repetition (robot arm motor) |
| 6 | 06/10 | 🐟 Fish sorting | Intern Moa | Dot and tail (fish sorting line) |
| 7 | 07/10 | 🐟 Fish sorting | Secret X1 | Lines and letters together · blit (grade scale) |
| 8 | 08/10 | 🔥 Cement process | Secret X2 | Color map · vmin/vmax (kiln thermal image) |
| 9 | 09/10 | 📊 Smart manufacturing | Secret X3 | GIF·MP4 saving (production report) |
| 10 | 10/10 | 🏭 Four factories | All members | Diagnosing five faults |
| 11 | Final | 🏭 Four factories | All members | 2×2 control room dashboard |

## What each card does
0. **Lab bench** — move the buttons and bars first; finish the 'Try it' task and get a green light
1. **Fill in the Python blanks (Colab only)** — fill only the `___①` spots and run. Hints · answers · answer code · actual run result (GIF)
2. **Dashboard with a prompt** — a prompt that, pasted into an AI, produces a single-HTML-file dashboard. Example results are in `dashboards/`
3. **Python code with a prompt** — get visualization code from an AI and check it with a checklist

## Figure
The cover (`img/cover.jpg`), the alternate cover, the thumbnail, and the 11 scene pictures (`assets/scenes/card_NN.webp`), one per card, were made with Genspark. The prompts are in [`docs/COVER.md`](docs/COVER.md). The lines in the scene pictures' empty speech bubbles are edited in `SCN` in `build/template.html`.

## Character material
Uses seven kinds of material from the [Fruit Fly Lab character expression library](https://adminmrobo.github.io/fruitfly-lab-expressions/) (expressions · action frames · 3D settings · hair arrangements · factory outfits and actions · series scenes · character DB). You can see them together in the 'Lab member album' at the bottom of the page. Secret X1~X3 speak for the first time in this episode, still without names.

## How to rebuild
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Card content, code, prompts: `build/cards.py` (`⟦answer⟧` in the code = blank)
- Lab bench engine: `build/lab.js` · page template: `build/template.html` · dashboard example template: `build/template_dash.html`

The 10 cards are newly written with factory cases, referring to the card structure of @eeanimation's "Animation with Matplotlib". All factory numbers are made-up values for practice.

---
Written by Ahn Sang-Sun (CEO, M-Robo Inc.) · sangsun.ahn@gmail.com · © 2026 All rights reserved.
AbaBot is a lab character, and its lines in the story are metaphors only, not investment advice.

---

<a id="zh"></a>

# 动态工厂仪表盘

**matplotlib 动画卡片 10 张 + 综合实习 —— 以四家工厂为例，研究室九位成员各讲一张**

网站：https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html

这是一本单页的小书，让智能工厂、水泥工艺、鱼类分拣、智能制造四家工厂的画面动起来，并借此学习 `FuncAnimation`。为了连初中生也能跟着读，采用亲切的口语体，难词在每张卡片里都有解释。

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，如果浏览器语言是支持的语言，就会切换到对应语言版本。通过译文地址进入时则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接打开 |
|---|---|---|
| 한국어 | `index.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接打开](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## 卡片结构

| # | 原版 | 工厂 | 讲解人 | 学习内容 |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 智能工厂 | 博士 | 动画 = 慢慢修改后重画（振动传感器 · 发型翻页） |
| 2 | 02/10 | 🔥 水泥工艺 | 助手小夏 | Figure · Axes · Line2D（窑炉温度） |
| 3 | 03/10 | 🔥 水泥工艺 | 果蝇研究员 | update 与 set_ydata（热点移动） |
| 4 | 04/10 | 📊 智能制造 | 算盘宝 | FuncAnimation · interval · 接住 ani（包装线） |
| 5 | 05/10 | 🤖 智能工厂 | 实习生西娅 | fps · 无缝循环（机器人手臂电机） |
| 6 | 06/10 | 🐟 鱼类分拣 | 实习生茉雅 | 点与尾巴（鱼类分拣线） |
| 7 | 07/10 | 🐟 鱼类分拣 | 未公开 X1 | 线条与文字一起 · blit（等级秤） |
| 8 | 08/10 | 🔥 水泥工艺 | 未公开 X2 | 色图 · vmin/vmax（窑炉热成像） |
| 9 | 09/10 | 📊 智能制造 | 未公开 X3 | GIF·MP4 保存（生产日报） |
| 10 | 10/10 | 🏭 四家工厂 | 全体成员 | 五种故障诊断 |
| 11 | 综合 | 🏭 四家工厂 | 全体成员 | 2×2 中控室仪表盘 |

## 每张卡片做什么
0. **实验台** —— 先用按钮和滑杆动一动，完成'动手试试'任务即可变绿灯
1. **Python 填空（仅限 Colab）** —— 只填 `___①` 处并运行。提供提示、答案、参考代码和实际运行结果（GIF）
2. **用提示词做仪表盘** —— 粘贴到 AI 即可得到一个 HTML 文件的仪表盘提示词。示例结果在 `dashboards/`
3. **用提示词写 Python 代码** —— 请 AI 写可视化代码，并用检查表核对

## 图
封面（`img/cover.jpg`）、替代封面、缩略图，以及每张卡片各一张的场景图 11 张（`assets/scenes/card_NN.webp`）都是用 Genspark 制作的。提示词见 [`docs/COVER.md`](docs/COVER.md)。场景图空白对话框里的台词，在 `build/template.html` 的 `SCN` 中修改。

## 角色资料
使用了[果蝇实验室角色表情库](https://adminmrobo.github.io/fruitfly-lab-expressions/)的七类资料（表情 · 动作帧 · 3D 设定 · 发型造型 · 工厂服装与动作 · 系列场景 · 角色数据库）。可在页面底部的'研究室成员相册'中查看。未公开 X1~X3 在本篇中首次不记名地开口说话。

## 重新生成
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- 卡片内容、代码、提示词：`build/cards.py`（代码中的 `⟦答⟧` = 填空处）
- 实验台引擎：`build/lab.js` · 页面模板：`build/template.html` · 仪表盘示例模板：`build/template_dash.html`

10 张卡片参考了 @eeanimation 的「Animation with Matplotlib」卡片结构，并以工厂案例重新撰写。工厂数字均为练习用虚构值。

---
文字 · 安尚善（(株)M-Robo 代表）· sangsun.ahn@gmail.com · © 2026 All rights reserved.
算盘宝是研究室角色，剧中台词只是比喻，不构成投资建议。

---

<a id="ja"></a>

# 動く工場ダッシュボード

**matplotlib アニメーションのカード10枚＋総合実習 — 4つの工場の事例、研究室の仲間9人が1枚ずつ説明します**

サイト: https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html

スマートファクトリー・セメント工程・魚選別・スマート製造、4つの工場の画面を動かしながら `FuncAnimation` を学ぶ1ページの本です。中学生でもついてこられるように「です・ます調」で書き、難しい言葉はカードごとに解説しています。

## 言語

このシリーズは、韓国語の原本と外国語版6種で読めます。

- 選び方：画面上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて来たとき、ブラウザの言語が対応言語であれば、その言語版に移ります。翻訳版のアドレスから入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版ファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## カードの構成

| # | 原本 | 工場 | 先生 | 学ぶこと |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 スマートファクトリー | 博士 | アニメーション＝少しずつ描き直すこと（振動センサー・ヘアのパラパラ漫画） |
| 2 | 02/10 | 🔥 セメント工程 | 助手ハル | Figure・Axes・Line2D（キルンの温度） |
| 3 | 03/10 | 🔥 セメント工程 | ショウジョウバエ研究員 | update と set_ydata（熱い場所の移動） |
| 4 | 04/10 | 📊 スマート製造 | 球算ボット | FuncAnimation・interval・ani を掴む（梱包ライン） |
| 5 | 05/10 | 🤖 スマートファクトリー | インターンのシア | fps・途切れない繰り返し（ロボットアームのモーター） |
| 6 | 06/10 | 🐟 魚選別 | インターンのモア | 点としっぽ（魚の選別ライン） |
| 7 | 07/10 | 🐟 魚選別 | 未公開X1 | 線と文字をいっしょに・blit（等級の秤） |
| 8 | 08/10 | 🔥 セメント工程 | 未公開X2 | 色の地図・vmin/vmax（かまの熱画像） |
| 9 | 09/10 | 📊 スマート製造 | 未公開X3 | GIF・MP4 保存（生産日報） |
| 10 | 10/10 | 🏭 4つの工場 | 仲間全員 | 故障5種の診断 |
| 11 | 総合 | 🏭 4つの工場 | 仲間全員 | 2×2 管制室ダッシュボード |

## カードごとにやること
0. **実験台** — ボタンやバーで先に動かしてみて、「やってみよう」の課題をクリアすると青信号
1. **Pythonの穴埋め（Colab 専用）** — `___①` の場所だけ埋めて実行。ヒント・答え・正解コード・実際の実行結果（GIF）
2. **プロンプトでダッシュボード** — AIに貼り付けると HTML ファイル1つのダッシュボードが出てくるプロンプト。例の結果は `dashboards/` に
3. **プロンプトでPythonコード** — AIに可視化コードをもらい、チェック表で確認

## 図
表紙（`img/cover.jpg`）・代替の表紙・サムネイルと、カードごとに1枚ずつ付く場面絵11枚（`assets/scenes/card_NN.webp`）は Genspark で作りました。プロンプトは [`docs/COVER.md`](docs/COVER.md) にあります。場面絵の空の吹き出しに入るセリフは `build/template.html` の `SCN` で直します。

## キャラクター資料
[ショウジョウバエ研究室のキャラクター表情ライブラリ](https://adminmrobo.github.io/fruitfly-lab-expressions/)の7種類の資料（表情・動作フレーム・3D設定・ヘアアレンジ・工場の服装と動作・シリーズの場面絵・キャラクターDB）を使っています。ページ下の「研究室の仲間のアルバム」で見られます。未公開X1〜X3 は今回初めて名前のないまま話します。

## 作り直し方
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- カードの内容・コード・プロンプト：`build/cards.py`（コード中の `⟦答⟧` ＝ 空欄）
- 実験台のエンジン：`build/lab.js` · ページの枠：`build/template.html` · ダッシュボード例の枠：`build/template_dash.html`

カード10枚は @eeanimation の「Animation with Matplotlib」のカード構成を参考に、工場の事例で新たに書き直しました。工場の数字はすべて練習用に作った値です。

---
文・安相善（(株)M-Robo 代表）· sangsun.ahn@gmail.com · © 2026 All rights reserved.
球算ボットは研究室のキャラクターで、劇中のセリフは比喩であり、投資の勧誘ではありません。

---

<a id="uz"></a>

# Harakatlanuvchi zavod boshqaruv paneli

**matplotlib animatsiyasi bo‘yicha 10 karta + yakuniy mashq — to‘rt zavod misolida, tadqiqot xonasining to‘qqiz a’zosi har birini tushuntiradi**

Sayt: https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html

Aqlli fabrika, sement jarayoni, baliq saralash va aqlli ishlab chiqarish — to‘rt zavodning ekranini harakatlantirib, `FuncAnimation` ni o‘rganadigan bir sahifalik kitob. O‘rta maktab o‘quvchisi ham qila olsin deb, «-ing» shaklida yozilgan; qiyin so‘zlar har kartada izohlangan.

## Til

Bu seriyani koreys asl nusxasi va 6 ta chet el tilidagi nusxada o‘qish mumkin.

- Tanlash: sahifa yuqorisidagi menyudagi 🌐 til tanlovi yoki o‘ng pastdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreys sahifasiga birinchi kirganda, brauzer tili qo‘llab-quvvatlansa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili orqali kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.til-kodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Karta tuzilmasi

| # | Asl karta | Zavod | O‘qituvchi | Nimani o‘rganasiz |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Aqlli fabrika | Doktor | Animatsiya = asta-sekin qayta chizish (tebranish sensori · soch flipbuki) |
| 2 | 02/10 | 🔥 Sement jarayoni | Yordamchi Haru | Figure · Axes · Line2D (pech harorati) |
| 3 | 03/10 | 🔥 Sement jarayoni | Meva pashshasi tadqiqotchisi | update va set_ydata (issiq joyning siljishi) |
| 4 | 04/10 | 📊 Aqlli ishlab chiqarish | AbaBot | FuncAnimation · interval · ani ni ushlab turish (o‘rash liniyasi) |
| 5 | 05/10 | 🤖 Aqlli fabrika | Stajyor Sia | fps · uzluksiz takror (robot qo‘l motori) |
| 6 | 06/10 | 🐟 Baliq saralash | Stajyor Moa | Nuqta va dum (baliq saralash liniyasi) |
| 7 | 07/10 | 🐟 Baliq saralash | Noma’lum X1 | Chiziq va matn birga · blit (daraja tarozisi) |
| 8 | 08/10 | 🔥 Sement jarayoni | Noma’lum X2 | Rang xaritasi · vmin/vmax (pech issiqlik rasmi) |
| 9 | 09/10 | 📊 Aqlli ishlab chiqarish | Noma’lum X3 | GIF·MP4 saqlash (ishlab chiqarish hisoboti) |
| 10 | 10/10 | 🏭 To‘rt zavod | Tadqiqot xonasining hammasi | Besh nosozlikni tashxislash |
| 11 | Yakuniy | 🏭 To‘rt zavod | Tadqiqot xonasining hammasi | 2×2 nazorat xonasi paneli |

## Har kartada nima qilinadi
0. **Tajriba stoli** — tugma va tayoqcha bilan avval harakatlantirib ko‘ring; 'Sinab ko‘ring' vazifasini bajarsangiz yashil chiroq yonadi
1. **Python bo‘sh joylarni to‘ldirish (faqat Colab)** — faqat `___①` joylarni to‘ldirib ijro eting. Maslahat, javob, javob kodi va haqiqiy ijro natijasi (GIF)
2. **So‘rov bilan boshqaruv paneli** — AI ga joylasangiz, bitta HTML faylli boshqaruv paneli chiqadigan so‘rov. Namunaviy natija `dashboards/` da
3. **So‘rov bilan Python kodi** — AI dan vizualizatsiya kodini oling va tekshiruv ro‘yxati bilan tekshiring

## Rasm
Muqova (`img/cover.jpg`), zaxira muqova va kichik rasmlar hamda har kartaga bittadan qo‘yilgan 11 ta sahna rasmi (`assets/scenes/card_NN.webp`) Genspark yordamida yaratilgan. So‘rovlar [`docs/COVER.md`](docs/COVER.md) da. Sahna rasmidagi bo‘sh nutq pufakchasidagi matn `build/template.html` dagi `SCN` da tahrirlanadi.

## Personaj materiallari
[Meva pashshasi tadqiqot xonasi personaj ifodalari kutubxonasi](https://adminmrobo.github.io/fruitfly-lab-expressions/) dan yetti tur material (ifoda · harakat kadrlari · 3D sozlama · soch turmagi · zavod kiyimi va harakati · seriya sahnasi · personaj ma’lumotlar bazasi) ishlatiladi. Sahifa pastidagi 'Tadqiqot xonasi albomi' da ko‘rish mumkin. Noma’lum X1~X3 bu qismda ilk bor nomsiz gapiradi.

## Qayta yaratish
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Karta matni, kod va so‘rovlar: `build/cards.py` (kodda `⟦javob⟧` = bo‘sh joy)
- Tajriba stoli dvigateli: `build/lab.js` · sahifa shabloni: `build/template.html` · boshqaruv paneli namunasi shabloni: `build/template_dash.html`

10 karta @eeanimation ning «Animation with Matplotlib» karta tuzilmasidan ilhomlanib, zavod misolida yangidan yozilgan. Zavod raqamlari hammasi mashq uchun o‘ylab topilgan.

---
Muallif — Ahn Sang-Sun (M-Robo kompaniyasi rahbari) · sangsun.ahn@gmail.com · © 2026 Barcha huquqlar himoyalangan.
AbaBot — tadqiqot xonasi personaji; sahnadagi gaplar faqat o‘xshatish, investitsiya tavsiyasi emas.

---

<a id="ru"></a>

# Движущаяся фабрика

**Анимация matplotlib: 10 карточек + итоговая работа — примеры четырёх фабрик, девять членов лаборатории объясняют по одной карточке**

Сайт: https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html

Это книжка на одной странице, в которой вы оживляете экраны четырёх фабрик — умной фабрики, цементного процесса, сортировки рыбы и умного производства — и учитесь `FuncAnimation`. Написано просто, с обращением на «ты», трудные слова объяснены в каждой карточке.

## Язык

Серия доступна на корейском оригинале и на шести переводах.

- Как выбрать: в меню вверху страницы — окошко 🌐 Язык, или значок 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, откроется перевод на этом языке. Если вы зашли по адресу перевода — откроется он же.
- Можно добавить `?lang=en` к адресу, чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Состав карточек

| # | Оригинал | Фабрика | Учитель | Чему учимся |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Умная фабрика | Доктор | Анимация = немного менять картинку и перерисовывать (датчик вибрации · перелистыватель причёски) |
| 2 | 02/10 | 🔥 Цементный процесс | Ассистент Хару | Figure · Axes · Line2D (температура печи) |
| 3 | 03/10 | 🔥 Цементный процесс | Исследователь-дрозофила | update и set_ydata (перемещение горячего места) |
| 4 | 04/10 | 📊 Умное производство | АбаБот | FuncAnimation · interval · удержание ani (линия упаковки) |
| 5 | 05/10 | 🤖 Умная фабрика | Стажёрка Сия | fps · бесшовный повтор (мотор роботизированной руки) |
| 6 | 06/10 | 🐟 Сортировка рыбы | Стажёрка Моа | Точка и хвост (линия сортировки рыбы) |
| 7 | 07/10 | 🐟 Сортировка рыбы | Секрет X1 | Линии и буквы вместе · blit (весы сортировки) |
| 8 | 08/10 | 🔥 Цементный процесс | Секрет X2 | Цветовые карты · vmin/vmax (тепловизор печи) |
| 9 | 09/10 | 📊 Умное производство | Секрет X3 | Сохранение в GIF·MP4 (суточный отчёт) |
| 10 | 10/10 | 🏭 Четыре фабрики | все члены лаборатории | Диагностика пяти ошибок |
| 11 | Итог | 🏭 Четыре фабрики | все члены лаборатории | Дашборд диспетчерской 2×2 |

## Что делаем в каждой карточке
0. **Стенд** — сначала двигаете кнопки и ползунки, выполнив задание «Попробуйте», загорается зелёный огонёк
1. **Заполнить пропуски в Python (только Colab)** — заполните `___①` и запустите. Подсказки, ответ, правильный код и результат реального запуска (GIF)
2. **Дашборд по промпту** — промпт, который при вставке в ИИ даёт дашборд из одного HTML-файла. Пример результата — в `dashboards/`
3. **Python-код по промпту** — получите код визуализации от ИИ и проверьте по чек-листу

## Рисунок
Обложка (`img/cover.jpg`), запасная обложка и миниатюры, а также 11 сюжетных картинок (по одной на карточку, `assets/scenes/card_NN.webp`) сделаны в Genspark. Промпты — в [`docs/COVER.md`](docs/COVER.md). Текст в пустых облачках сюжетных картинок правится в `SCN` в `build/template.html`.

## Материалы персонажей
Используются семь материалов из [библиотеки выражений персонажей лаборатории дрозофил](https://adminmrobo.github.io/fruitfly-lab-expressions/) (выражения · кадры движения · 3D-настройка · причёски · костюмы и позы · сюжетные сцены · база персонажей). Их можно просмотреть в «Альбоме членов лаборатории» внизу страницы. Секреты X1–X3 в этом выпуске впервые говорят, хотя без имён.

## Как пересобрать
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Содержание карточек, код, промпты: `build/cards.py` (в коде `⟦ответ⟧` = пропуск)
- Движок стенда: `build/lab.js` · шаблон страницы: `build/template.html` · шаблон примера дашборда: `build/template_dash.html`

10 карточек написаны заново на примерах фабрик по структуре «Animation with Matplotlib» @eeanimation. Цифры фабрик придуманы для тренировки.

---
Автор · Ан Сансун (генеральный директор M-Robo) · sangsun.ahn@gmail.com · © 2026 All rights reserved.
АбаБот — персонаж лаборатории, его реплики в сюжете — метафора, а не инвестиционная рекомендация.

---

<a id="vi"></a>

# Bảng điều khiển nhà máy chuyển động

**Thẻ hoạt ảnh matplotlib 10 tấm + bài tập tổng hợp — qua bốn nhà máy, chín thành viên nhóm nghiên cứu giải thích từng thẻ**

Trang web: https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html

Đây là một trang sách giúp bạn làm cho màn hình nhà máy chuyển động và học `FuncAnimation` qua bốn nhà máy: nhà máy thông minh, công đoạn xi măng, phân loại cá, sản xuất thông minh. Viết theo giọng thân thiện để học sinh cấp hai cũng làm theo được, và các từ khó được giải thích trong từng thẻ.

## Ngôn ngữ

Bộ sách này có bản tiếng Hàn gốc và sáu bản dịch ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/moving_factory_dashboard/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc thẻ

| # | Thẻ gốc | Nhà máy | Giáo viên | Học gì |
|---|---|---|---|---|
| 1 | 01/10 | 🤖 Nhà máy thông minh | Tiến sĩ | Hoạt ảnh = vẽ lại từng chút một (cảm biến rung · flipbook tóc) |
| 2 | 02/10 | 🔥 Công đoạn xi măng | Trợ lý Haru | Figure · Axes · Line2D (nhiệt độ lò nung) |
| 3 | 03/10 | 🔥 Công đoạn xi măng | Nhà nghiên cứu Ruồi giấm | update và set_ydata (di chuyển vị trí nóng) |
| 4 | 04/10 | 📊 Sản xuất thông minh | AbaBot | FuncAnimation · interval · giữ ani (dây chuyền đóng gói) |
| 5 | 05/10 | 🤖 Nhà máy thông minh | Thực tập sinh Sia | fps · lặp liền mạch (motor cánh tay robot) |
| 6 | 06/10 | 🐟 Phân loại cá | Thực tập sinh Moa | Điểm và đuôi (dây chuyền phân loại cá) |
| 7 | 07/10 | 🐟 Phân loại cá | Bí mật X1 | Đường và chữ cùng nhau · blit (cân phân hạng) |
| 8 | 08/10 | 🔥 Công đoạn xi măng | Bí mật X2 | Bản đồ màu · vmin/vmax (nhiệt lò nung) |
| 9 | 09/10 | 📊 Sản xuất thông minh | Bí mật X3 | Lưu GIF·MP4 (nhật ký sản xuất) |
| 10 | 10/10 | 🏭 Bốn nhà máy | Toàn bộ nhóm nghiên cứu | Chẩn đoán năm lỗi |
| 11 | Tổng hợp | 🏭 Bốn nhà máy | Toàn bộ nhóm nghiên cứu | Bảng điều khiển phòng giám sát 2×2 |

## Việc làm trong từng thẻ
0. **Bàn thí nghiệm** — thử di chuyển bằng nút và thanh trước; hoàn thành bài 'Thử làm' thì đèn xanh
1. **Điền chỗ trống Python (chỉ dùng Colab)** — chỉ điền vào chỗ `___①` rồi chạy. Có gợi ý, đáp án, code đáp án và kết quả chạy thực tế (GIF)
2. **Bảng điều khiển bằng prompt** — prompt để dán vào AI và nhận về bảng điều khiển là một tệp HTML. Kết quả ví dụ ở `dashboards/`
3. **Code Python bằng prompt** — nhận code trực quan hóa từ AI và kiểm tra bằng bảng kiểm

## Hình
Ảnh bìa (`img/cover.jpg`), ảnh bìa thay thế, ảnh thu nhỏ và 11 ảnh cảnh (`assets/scenes/card_NN.webp`), mỗi thẻ một tấm, được làm bằng Genspark. Prompt nằm trong [`docs/COVER.md`](docs/COVER.md). Lời thoại điền vào bong bóng trống của ảnh cảnh được chỉnh trong `SCN` của `build/template.html`.

## Tài liệu nhân vật
Sử dụng bảy loại tài liệu từ [Thư viện biểu cảm nhân vật phòng thí nghiệm ruồi giấm](https://adminmrobo.github.io/fruitfly-lab-expressions/) (biểu cảm · khung động tác · thiết lập 3D · kiểu tóc · trang phục nhà máy và động tác · tranh cảnh loạt phim · DB nhân vật). Có thể xem ở phần 'Album thành viên nhóm nghiên cứu' bên dưới trang. Bí mật X1~X3 lần này lần đầu tiên nói mà không có tên.

## Tự làm lại
```bash
pip install numpy pandas matplotlib pillow
python build/prep_assets.py <fruitfly-lab-expressions 경로> <ahnboat_lab_explainer 경로>   # 그림 고르기 (한 번)
python build/build.py            # 카드 코드 실행 → index.html, assets/img/*.gif, dashboards/*.html
python build/build.py control    # 카드 하나만 시험 (출력만)
```
- Nội dung thẻ · code · prompt: `build/cards.py` (`⟦đáp⟧` trong code = chỗ trống)
- Động cơ bàn thí nghiệm: `build/lab.js` · khung trang: `build/template.html` · khung ví dụ bảng điều khiển: `build/template_dash.html`

10 thẻ được viết lại theo bối cảnh nhà máy, tham khảo cấu trúc thẻ của "Animation with Matplotlib" của @eeanimation. Các con số nhà máy đều là giá trị bịa ra để luyện tập.

---
Viết bởi Ahn Sangsun (Giám đốc điều hành M-Robo) · sangsun.ahn@gmail.com · © 2026 All rights reserved.
AbaBot là nhân vật của phòng nghiên cứu; lời thoại trong truyện chỉ là ví von, không phải khuyến nghị đầu tư.
