# Master Souls

> **대가의 영혼이 AI 에이전트에 깃든다.**  
> *"예쁘게·잘 만들어줘"* 같은 추상적 프롬프트 대신, 각 분야 대가들의 검증된 문법으로 일하게 하세요.

[English](README.md) | **한국어**

`master-souls`는 [`skills.sh`](https://skills.sh) / [Agent Skills](https://agentskills.io) 표준을 따르는 오픈소스 멀티 도메인 스킬 컬렉션입니다. 단순한 톤 모방 프롬프트 모음이 아니라, 각 분야 대가들의 핵심 철학·단계별 실행 워크플로·AI 슬롭 금지 목록·100점 셀프 채점 루브릭·실전 주석 레퍼런스, 그리고 시각·문서 분야용 실행 가능 HTML/SVG 템플릿과 자동 검증 스크립트까지 묶어 제공합니다.

---

## 빠른 설치

`skills` CLI로 전체 10개 스킬을 한 번에 설치할 수 있습니다(Claude Code, Cursor, Codex, Windsurf, Gemini CLI 등 Agent Skills 호환 도구 지원).

```bash
npx skills add needsbuilder/master-souls
```

설치 전 스킬 목록 확인:

```bash
npx skills add needsbuilder/master-souls --list
```

원하는 대가 스킬만 골라서 설치:

```bash
npx skills add needsbuilder/master-souls --skill steve-jobs-keynote
npx skills add needsbuilder/master-souls --skill amazon-6pager
npx skills add needsbuilder/master-souls --skill edward-tufte-charts
```

---

## v1 대가 라인업 (5개 분야 x 2명 = 총 10개 스킬)

| 분야 | 스킬명 | 영감 출처 (비공식) | 핵심 문법 | 추가 포함 에셋 |
| :--- | :--- | :--- | :--- | :--- |
| **발표 · 슬라이드** | [`steve-jobs-keynote`](skills/steve-jobs-keynote/SKILL.md) | Steve Jobs & Apple Keynote | 1 Slide 1 Message, 3막 서사, 60:30:10 벤토·시네마틱 시각화 | 16:9 HTML->PDF 템플릿 + 오버플로 검증기 |
| **발표 · 슬라이드** | [`mckinsey-deck`](skills/mckinsey-deck/SKILL.md) | McKinsey & Company | 피라미드 원칙, Action Title, SCQA, MECE 데이터 차트 | 16:9 HTML->PDF 덱 + 구조 검증기 |
| **마케팅 · 카피** | [`david-ogilvy-copy`](skills/david-ogilvy-copy/SKILL.md) | David Ogilvy | 리서치 기반 팩트 우선 카피, 헤드라인 80% 법칙, 구체적 증거 | 헤드라인 12공식 + 주석 달린 Before/After 3편 |
| **마케팅 · 카피** | [`april-dunford-positioning`](skills/april-dunford-positioning/SKILL.md) | April Dunford | 5단계 포지셔닝 캔버스(경쟁 대안 -> 차별 속성 -> 가치 -> 타깃 -> 카테고리) | 포지셔닝 캔버스 + 세일즈 내러티브 가이드 |
| **영상 · 스토리텔링** | [`mrbeast-retention-script`](skills/mrbeast-retention-script/SKILL.md) | MrBeast (Jimmy Donaldson) | 제목·썸네일 선기획, 첫 5초 클릭-페이오프 계약, 30초 패턴 리셋 | 리텐션 진단표 + 2단 시각/대본 스크립트 |
| **영상 · 스토리텔링** | [`pixar-story-spine`](skills/pixar-story-spine/SKILL.md) | Pixar & 22원칙 | 8비트 스토리 스파인, "그래서 / 하지만" 인과 전개, 셋업-페이오프 | 22원칙 실전 필터 + 런칭/창업자 비트시트 |
| **기획 · 글쓰기** | [`amazon-6pager`](skills/amazon-6pager/SKILL.md) | Amazon Working Backwards | 불릿 남발 금지 서사 문장, PR/FAQ, 모호어(Weasel Word) 제거 | 인쇄용 모노크롬 HTML + 서사 밀도 검증기 |
| **기획 · 글쓰기** | [`paul-graham-essay`](skills/paul-graham-essay/SKILL.md) | Paul Graham | 반직관적 통찰 시작, 군더더기 없는 짧은 문장, 자기 반박형 사고 전개 | 평서문 치환표 + 주석 달린 에세이 예시 |
| **디자인 · 데이터** | [`dieter-rams-ui`](skills/dieter-rams-ui/SKILL.md) | Dieter Rams (좋은 디자인 10원칙) | 덜어냄의 미학, 정직한 어포던스, 모노크롬 + 단일 기능 포인트 컬러 | 10원칙 UI 감사표 + HTML/CSS 개선 예시 |
| **디자인 · 데이터** | [`edward-tufte-charts`](skills/edward-tufte-charts/SKILL.md) | Edward Tufte | Data-Ink Ratio 극대화, Chartjunk 제거, 직접 라벨링·스몰 멀티플 | 순수 SVG 차트 키트 + 차트정크 검증기 |

모든 스킬은 사용자가 한국어로 요청하면 한국어 결과물로, 영어로 요청하면 영어 결과물로 자동 대응합니다.

---

## 실제 영상 · 애니메이션 A/B 비교 (같은 모델 · 같은 프롬프트)

문서·이미지뿐 아니라 **HyperFrames(`1920x1080`, `30fps`, `15초`)** 로 실제 애니메이션과 모션 그래픽 영상까지 독립 세션에서 비교 렌더링했습니다.

### 1. 2D 캐릭터 애니메이션 단편 (`Claude Opus 5.5` 순정 vs `Claude Opus 5.5` + `pixar-story-spine`)
같은 모델, 같은 프롬프트(*"The Last Spark"* - 비 오는 밤 창턱을 건너 시든 새싹에 마지막 불씨를 전하는 작은 등불 로봇 Milo). 스킬에 내장된 [`assets/reference-sheet.png`](skills/pixar-story-spine/assets/reference-sheet.png) (4막 픽사 컬러 스크립트 + 4단 깊이 레퍼런스 시트)를 직접 보고 제작했습니다.
- **왼쪽 (순정)**: 무표정한 알 로봇, 오프닝 타이틀 방해, 단조로운 배경, `"A LIGHT WORTH SHARING"` 설교체 부제.
- **오른쪽 (`pixar-story-spine` + 시각 레퍼런스 시트)**: 3겹 도시 야경·보케·달빛 빗줄기, 따뜻한 은신처, 결연한 눈썹과 팔로 불꽃 감싸기 -> 폭풍 최저점 -> 가슴 유리문을 열어 마지막 불씨를 건네는 연기 -> 모서리 어두운 밤(`#0E0C16`)을 살린 채 국소적인 금빛 꽃·반딧불·림라이트·물웅덩이 반사로 마무리.

![Opus 5.5 Pixar Animation Comparison](showcase/animation-benchmark/preview.gif)

고화질 좌우 비교 MP4: [`comparison-side-by-side.mp4`](showcase/animation-benchmark/comparison-side-by-side.mp4) | 원본 코드: [순정](showcase/animation-benchmark/baseline/index.html) · [스킬 적용](showcase/animation-benchmark/with-skill/index.html)

### 2. 제품 런칭 모션 그래픽 (순정 vs `mrbeast-retention-script` + `steve-jobs-keynote`)
- **왼쪽 (순정)**: 15초 내내 동일한 다크 네이비 카드 배경 유지, 핵심 숫자 페이오프가 11초에 뒤늦게 등장.
- **오른쪽 (`mrbeast-retention-script` + `steve-jobs-keynote`)**: 0초 즉각 `45 MIN -> 3 MIN` 훅, 3초마다 다크/화이트 스테이지 패턴 리셋, 노이즈 파형->온디바이스 엔진->로컬 방화벽 SVG 파이프라인.

![RelayNote Motion Graphics Comparison](showcase/video-benchmark/preview.gif)

고화질 좌우 비교 MP4: [`comparison-side-by-side.mp4`](showcase/video-benchmark/comparison-side-by-side.mp4) | 원본 코드: [순정](showcase/video-benchmark/baseline/index.html) · [스킬 적용](showcase/video-benchmark/with-skill/index.html)

---

## 실전 A/B 벤치마크: 10개 스킬 전체 Before vs After

10개 스킬 전부를 **독립된 Control(스킬 미적용) vs Treatment(스킬 적용) 세션**에서 동일한 모델·동일한 프롬프트로 실행해 비교했습니다. 상세 리포트와 검증 재현 명령은 **[`showcase/README.md`](showcase/README.md)** 에서 확인할 수 있습니다.

### 시각 · 문서 스킬 5종 (Headless Chrome 실제 렌더링 비교)

#### 1. `steve-jobs-keynote` - 슬라이드당 텍스트 **-71% 감축** (미적용 FAIL 91.8단어 -> 적용 PASS 26.8단어 + 65% 맞춤형 아키텍처 SVG)
| 미적용 (Baseline) | `steve-jobs-keynote` 적용 |
| :---: | :---: |
| ![Keynote Baseline](showcase/assets/steve-jobs-keynote-baseline.png) | ![Keynote With Skill](showcase/assets/steve-jobs-keynote-with-skill.png) |

#### 2. `mckinsey-deck` - 슬라이드당 텍스트 **-47% 감축** (미적용 FAIL 하단 플로팅 바·368단어 과밀 -> 적용 PASS 133.3단어, 파트너급 듀얼 차트 그리드)
| 미적용 (Baseline) | `mckinsey-deck` 적용 |
| :---: | :---: |
| ![McKinsey Baseline](showcase/assets/mckinsey-deck-baseline.png) | ![McKinsey With Skill](showcase/assets/mckinsey-deck-with-skill.png) |

#### 3. `dieter-rams-ui` - 가짜 사이드바·KPI 카드 4개·알약 배지 제거, 모든 설정과 로그 5건을 단일 평면에 정돈
| 미적용 (Baseline) | `dieter-rams-ui` 적용 |
| :---: | :---: |
| ![Rams UI Baseline](showcase/assets/dieter-rams-ui-baseline.png) | ![Rams UI With Skill](showcase/assets/dieter-rams-ui-with-skill.png) |

#### 4. `amazon-6pager` - 미적용 FAIL (불릿 **39.5%**, 모호어 1건) -> 적용 PASS (불릿 **0.0%**, 38개 서사 문단, 모호어 0건, 모노그래프 마스트헤드)
| 미적용 (Baseline) | `amazon-6pager` 적용 |
| :---: | :---: |
| ![Amazon 6-Pager Baseline](showcase/assets/amazon-6pager-baseline.png) | ![Amazon 6-Pager With Skill](showcase/assets/amazon-6pager-with-skill.png) |

#### 5. `edward-tufte-charts` - 미적용 FAIL (SVG 접근성·출처 등 **6건 위반**) -> 적용 PASS (SVG 11종 **0건 위반**, 4종 터프티 브로드시트: 선·화이트컷 막대·스파크라인·스몰 멀티플)
| 미적용 (Baseline) | `edward-tufte-charts` 적용 |
| :---: | :---: |
| ![Tufte Charts Baseline](showcase/assets/edward-tufte-charts-baseline.png) | ![Tufte Charts With Skill](showcase/assets/edward-tufte-charts-with-skill.png) |

### 영상 · 카피 · 포지셔닝 · 글쓰기 스킬 5종 (자동 검증기 기반 전후 비교 카드)

비시각 5종에도 전용 Node.js 자동 검증기를 탑재해 **10개 스킬 전부 `npm run benchmark:verify`로 Baseline FAIL (10/10) -> With-Skill PASS (10/10)** 를 검증합니다.

#### 6. `mrbeast-retention-script` - 미적용 FAIL (50자 이하 제목 0/5, `"Hey guys"` 슬롭) -> 적용 PASS (40~43자 제목 3/3, 19비트 28초 이내 리셋) - [Before](showcase/benchmarks/mrbeast-retention-script/baseline.md) · [After](showcase/benchmarks/mrbeast-retention-script/with-skill.md)
![MrBeast Retention Script Diff](showcase/assets/mrbeast-retention-script-diff.png)

#### 7. `pixar-story-spine` - 미적용 FAIL (주인공 결함 0건, 인과 연결어 0/6) -> 적용 PASS (결함·이해관계 5건, `Therefore/But` 6/6, 57줄 촬영본) - [Before](showcase/benchmarks/pixar-story-spine/baseline.md) · [After](showcase/benchmarks/pixar-story-spine/with-skill.md)
![Pixar Story Spine Diff](showcase/assets/pixar-story-spine-diff.png)

#### 8. `david-ogilvy-copy` - 미적용 FAIL (헤드라인 탐색 0안) -> 적용 PASS (10공식 중 3안 선정, 검증 수치 9종, 금지 버즈워드 0건) - [Before](showcase/benchmarks/david-ogilvy-copy/baseline.md) · [After](showcase/benchmarks/david-ogilvy-copy/with-skill.md)
![David Ogilvy Copy Diff](showcase/assets/david-ogilvy-copy-diff.png)

#### 9. `april-dunford-positioning` - 미적용 FAIL (90년대 Mad-Libs 문장, 핵심 요소 누락) -> 적용 PASS (5/5 순차 캔버스 + 3종 카테고리 테스트 + 5비트 세일즈) - [Before](showcase/benchmarks/april-dunford-positioning/baseline.md) · [After](showcase/benchmarks/april-dunford-positioning/with-skill.md)
![April Dunford Positioning Diff](showcase/assets/april-dunford-positioning-diff.png)

#### 10. `paul-graham-essay` - 미적용 FAIL (5단 학교 에세이, 반문 0회) -> 적용 PASS (클리셰 0건, 중반 자기 반박 2회, 짧은 펀치 문장 18.2%) - [Before](showcase/benchmarks/paul-graham-essay/baseline.md) · [After](showcase/benchmarks/paul-graham-essay/with-skill.md)
![Paul Graham Essay Diff](showcase/assets/paul-graham-essay-diff.png)

-> 10개 스킬 전체 검증 재현 명령(`npm run benchmark:verify`)과 상세 분석은 **[`showcase/README.md`](showcase/README.md)** 참고.

---

## 공통 4단 품질 규격

모든 스킬은 [docs/skill-spec.md](docs/skill-spec.md)의 4단 구조와 자동 린터 기준을 통과해야 합니다.

1. **Core Philosophy** - 추상적 표어가 아닌 검증 가능한 실무 원칙 3~5개
2. **Step-by-Step Execution Workflow** - 입력 수집부터 레퍼런스 참조, 초안 작성, 검증 스크립트 실행까지의 단계별 절차
3. **Banned AI Slop Patterns** - LLM이 습관적으로 만드는 저품질 패턴과 대가 기준 대체안 매핑
4. **Self-Scoring Rubric** - 100점 만점(85점 미만 제출 금지) 자가 채점표

---

## 로컬 검증 및 기여 방법

Node.js 18 이상 환경에서 외부 의존성 없이 바로 검증하고 새 대가 스킬을 스캐폴딩할 수 있습니다.

```bash
# 전체 스킬 frontmatter·4단 구조·레퍼런스·표기 규칙 검증
npm run validate

# 시각/문서 스킬 4종의 검증 스크립트를 기본 HTML 템플릿으로 스모크 테스트
npm run test:scripts

# 새 대가 스킬 스캐폴딩 생성
npm run scaffold -- <skill-name> <domain> "<Master Name>"
```

자세한 기여 절차는 [CONTRIBUTING.md](CONTRIBUTING.md)를 참고해 주세요.

---

## 비공식 저작권·브랜딩 안내

**Master Souls**의 모든 스킬은 공개된 원칙·저서·강연·방법론을 바탕으로 커뮤니티가 독자 제작한 **비공식(Unofficial / Inspired by)** 가이드입니다.

- Apple, McKinsey & Company, Ogilvy, April Dunford, MrBeast, Pixar, Amazon, Paul Graham, Braun / Dieter Rams, Edward Tufte 등과 공식 제휴·후원·승인 관계가 없습니다.
- 유료·저작권 원본 자료나 비공개 문서를 포함하지 않으며, 모든 코드·템플릿·예시는 직접 작성되어 [MIT 라이선스](LICENSE)로 배포됩니다.
