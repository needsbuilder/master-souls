# Master Souls

> ***"예쁘게·잘 만들어줘"*** **는 이제 그만. 시각 레퍼런스 시트와 자동 검증기로 AI 슬롭을 원천 차단하는 멀티 도메인 스킬 엔진.**

[English](README.md) | **한국어** | **[라이브 인터랙티브 데모 (Before/After 슬라이더 + 실제 HTML 체험)](https://needsbuilder.github.io/master-souls/)**

![같은 한 줄 프롬프트, 세 개의 완전히 다른 결과물](docs/hero-3way.png)

**Master Souls**는 뻔한 페르소나 프롬프트 모음이 아닙니다. [`skills.sh`](https://skills.sh) / [Agent Skills](https://agentskills.io) 표준 아래 **4가지 실전 엔지니어링 산출물**을 묶어 결과물의 바닥과 천장을 동시에 끌어올립니다.

1. **1600x1000 시각·구조 레퍼런스 시트** (`assets/reference-sheet.png`) - 멀티모달 에이전트가 작업 전 직접 이미지를 열고 그리드 비율·색상 비율·타이포 위계를 그대로 재현합니다.
2. **제로 CDN HTML/SVG 기준 템플릿** (`assets/*.html`) - 발표자료, 차트, UI, 인쇄용 기획서용 실행 가능 블루프린트.
3. **자동 품질 검증 스크립트 10종** (`scripts/check-*.mjs`) - 외부 의존성 없는 Node.js 린터 (`npm run benchmark:verify`: **미적용 FAIL 10/10 -> 적용 PASS 10/10**).
4. **품질 게이트 내장 HTML->PDF 내보내기 CLI** (`npm run export:pdf`) - 검증기를 먼저 통과해야만 Headless Chrome으로 인쇄용 PDF를 뽑아줍니다.

---

## 한 줄 설치

Claude Code, Cursor, Codex, Windsurf, Gemini CLI 등 Agent Skills 호환 에이전트에서 바로 설치됩니다.

```bash
# 전체 10개 스킬 설치
npx skills add needsbuilder/master-souls

# 핵심 시각·문서 스킬만 선택 설치
npx skills add needsbuilder/master-souls --skill dieter-rams-ui
npx skills add needsbuilder/master-souls --skill steve-jobs-keynote
npx skills add needsbuilder/master-souls --skill mckinsey-deck
npx skills add needsbuilder/master-souls --skill edward-tufte-charts
```

---

## 라이브 인터랙티브 데모에서 직접 비교하기

스크린샷만 보지 말고, 브라우저에서 **Before/After 드래그 슬라이더**를 직접 끌어보고 **실제 생성된 HTML 발표자료·UI·차트**를 눌러보세요.

-> **[https://needsbuilder.github.io/master-souls/](https://needsbuilder.github.io/master-souls/)**

- 5종 핵심 시각 스킬 Before/After 드래그 커튼 슬라이더
- 실제 생성된 5장짜리 키노트·맥킨지 덱, 인터랙티브 웹훅 UI, 터프티 차트 라이브 프리뷰 모달
- 10개 스킬 전체 `1600x1000` 시각 레퍼런스 시트 갤러리 & 원클릭 설치 복사

---

## 대표 시각 · 문서 스킬 전후 비교 (1초 만에 확인되는 차이)

### 1. `dieter-rams-ui` - 가짜 SaaS 대시보드 vs 브라운 단일 평면 UI
- **검증기 (`check-ui-restraint.mjs`)**: 미적용 **FAIL** (요청 없는 사이드바·KPI 카드 4개·알약 배지 6개·25px 그림자) -> 적용 **PASS** (단일 `#FFFFFF` 시트, 주황 포인트 `#D9480F` 1곳, 모든 설정과 로그 5건 한 화면 정돈).

| 미적용 (Baseline) | `dieter-rams-ui` 적용 |
| :---: | :---: |
| ![Rams UI Baseline](showcase/assets/dieter-rams-ui-baseline.png) | ![Rams UI With Skill](showcase/assets/dieter-rams-ui-with-skill.png) |

### 2. `edward-tufte-charts` - 이중축 겹침 차트 vs 한국어 터프티 브로드시트 (1줄 프롬프트)
- **검증기 (`check-svg-chartjunk.mjs`)**: `1월=100` 단일 지수로 이중축 왜곡 제거 + 0 기준선 화이트 컷 막대(`Lie Factor = 1.00`) + IQR 음영 인라인 스파크라인 표까지 한 화면 구성 (**SVG 7종 위반 0건 PASS**).

| 미적용 (Baseline) | `edward-tufte-charts` 적용 |
| :---: | :---: |
| ![Korean Chart Baseline](showcase/experiments/exp3-korean-chart/baseline.png) | ![Korean Chart Tufte](showcase/experiments/exp3-korean-chart/tufte.png) |

### 3. `amazon-6pager` - 불릿 덤프 기획서 vs 서사 중심 모노그래프
- **검증기 (`check-narrative-density.mjs`)**: 미적용 **FAIL** (불릿 `39.5%`, 모호어 검출) -> 적용 **PASS** (불릿 `0.0%` / 38개 서사 문단, 모호어 `0`건, 단일 책임자 지표표).

| 미적용 (Baseline) | `amazon-6pager` 적용 |
| :---: | :---: |
| ![Amazon 6-Pager Baseline](showcase/assets/amazon-6pager-baseline.png) | ![Amazon 6-Pager With Skill](showcase/assets/amazon-6pager-with-skill.png) |

---

## v1 전체 라인업 (5개 분야 x 2명 = 10개 스킬)

| 분야 | 스킬명 | 영감 출처 (비공식) | 시각 레퍼런스 | 자동 검증기 (`미적용 -> 적용`) |
| :--- | :--- | :--- | :---: | :--- |
| **디자인 · 데이터** | [`dieter-rams-ui`](skills/dieter-rams-ui/SKILL.md) | Dieter Rams (10원칙) | [시트](skills/dieter-rams-ui/assets/reference-sheet.png) | `check-ui-restraint.mjs` (`FAIL -> PASS`) |
| **디자인 · 데이터** | [`edward-tufte-charts`](skills/edward-tufte-charts/SKILL.md) | Edward Tufte | [시트](skills/edward-tufte-charts/assets/reference-sheet.png) | `check-svg-chartjunk.mjs` (`FAIL -> PASS`) |
| **발표 · 슬라이드** | [`steve-jobs-keynote`](skills/steve-jobs-keynote/SKILL.md) | Steve Jobs & Apple Keynote | [시트](skills/steve-jobs-keynote/assets/reference-sheet.png) | `check-slide-overflow.mjs` (`FAIL -> PASS`) |
| **발표 · 슬라이드** | [`mckinsey-deck`](skills/mckinsey-deck/SKILL.md) | McKinsey & Company | [시트](skills/mckinsey-deck/assets/reference-sheet.png) | `check-deck-structure.mjs` (`FAIL -> PASS`) |
| **기획 · 글쓰기** | [`amazon-6pager`](skills/amazon-6pager/SKILL.md) | Amazon Working Backwards | [시트](skills/amazon-6pager/assets/reference-sheet.png) | `check-narrative-density.mjs` (`FAIL -> PASS`) |
| **기획 · 글쓰기** | [`paul-graham-essay`](skills/paul-graham-essay/SKILL.md) | Paul Graham | [시트](skills/paul-graham-essay/assets/reference-sheet.png) | `check-pg-essay.mjs` (`FAIL -> PASS`) |
| **마케팅 · 카피** | [`david-ogilvy-copy`](skills/david-ogilvy-copy/SKILL.md) | David Ogilvy | [시트](skills/david-ogilvy-copy/assets/reference-sheet.png) | `check-ogilvy-copy.mjs` (`FAIL -> PASS`) |
| **마케팅 · 카피** | [`april-dunford-positioning`](skills/april-dunford-positioning/SKILL.md) | April Dunford | [시트](skills/april-dunford-positioning/assets/reference-sheet.png) | `check-positioning-canvas.mjs` (`FAIL -> PASS`) |
| **영상 · 스토리** | [`mrbeast-retention-script`](skills/mrbeast-retention-script/SKILL.md) | MrBeast (Jimmy Donaldson) | [시트](skills/mrbeast-retention-script/assets/reference-sheet.png) | `check-retention-script.mjs` (`FAIL -> PASS`) |
| **영상 · 스토리** | [`pixar-story-spine`](skills/pixar-story-spine/SKILL.md) | Pixar & 22원칙 | [시트](skills/pixar-story-spine/assets/reference-sheet.png) | `check-story-spine.mjs` (`FAIL -> PASS`) |

---

## 로컬 CLI 도구 (외부 의존성 없음, Node >= 18)

```bash
# 전체 스킬 구조·레퍼런스 시트·검증기 점검
npm run validate

# 10개 스킬 전체 A/B 자동 검증 재현 (Baseline FAIL 10/10 -> With-Skill PASS 10/10)
npm run benchmark:verify

# 품질 검증 통과 시에만 인쇄용 PDF로 변환
npm run export:pdf -- showcase/experiments/exp1-korean-deck/steve-jobs.html out.pdf

# 새 대가 스킬 스캐폴딩
npm run scaffold -- <skill-name> <domain> "<Master Name>"
```

자세한 10종 A/B 원본 비교는 **[`showcase/README.md`](showcase/README.md)**, 기여 가이드는 **[`CONTRIBUTING.md`](CONTRIBUTING.md)** 를 참고해 주세요.

---

## 비공식 저작권·브랜딩 안내

**Master Souls**의 모든 스킬은 공개된 원칙·저서·강연·방법론을 바탕으로 커뮤니티가 독자 제작한 **비공식(Unofficial / Inspired by)** 가이드입니다. 언급된 인물·기업과 공식 제휴 관계가 없으며, 모든 코드·시각 레퍼런스 시트·템플릿·검증기는 [MIT 라이선스](LICENSE)로 배포됩니다.
