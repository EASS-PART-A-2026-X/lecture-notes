# EASS · Class X — Course guide

<!-- {% raw %} -->

New here? [Set up before class: Part A](guides/student-setup.md#part-a-before-the-first-meeting).

Build one product in three stages and get three changes merged upstream.

- **HIT:** Engineering of Advanced Software Solutions, Class X, Semester A 2026–2027 (<span lang="he">תשפ״ז</span>). Instructor: Yossi Eliaz.
- **Zoom (link from instructor):** Mondays 16:00 Asia/Jerusalem; 19 Oct 2026 only: 18:00.
- **Required stack:** FastAPI, Pydantic, Pydantic AI, Docker.
- **Materials:** [Website](https://eass-part-a-2026-x.github.io/lecture-notes/) · [Complete PDF](https://eass-part-a-2026-x.github.io/lecture-notes/EASS-Class-X-course.pdf)

You can build **with** assistants; from Lecture 6, build **an agent**.

**On this page:** [Start here](#start-here) · [Assignments](#assignments-and-deadlines) · [Calendar](#calendar-and-13-meeting-schedule) · [FAQ](#frequently-asked-questions)

## Start here

1. **Setup A.** Complete [Student setup, Part A](guides/student-setup.md#part-a-before-the-first-meeting) before class: your own free GitHub account, verified email and GitHub CLI login. [Part B](guides/student-setup.md#part-b-at-the-end-of-lecture-1) follows the demo at the end of Lecture 1.
2. **Check rules.** Pick [one product domain](guides/assignments-and-rules.md#three-service-product-requirements) and [check 2–3 upstream projects](guides/assignments-and-rules.md#qualifying-repositories) now. Pull request (PR) reviews can take weeks.
3. **Open your week.** Read the required <a id="reading-map" name="reading-map" href="guides/learning-map.md#the-class-by-class-path">Learning map</a> in week 1, then each week's row. Read [Lecture 1: Before you start](lectures/01-environment-git-docker-ai.md#before-you-start) the evening before. If stuck, bring one blocker in [PARD](lectures/01-environment-git-docker-ai.md#asking-for-help-the-pard-template) format.

[Reference card](guides/reference-card.md) for lookups · <a id="optional-factoryops-and-the-metamachine" name="optional-factoryops-and-the-metamachine" href="guides/optional-depth.md">Optional depth, including FactoryOps</a>. The PDF is for reference, not weekly reading.

## Assignments and deadlines

Deadlines are at 23:59 Israel time. Both tracks are mandatory. Submit through the instructor's channel. See [Assignments and rules](guides/assignments-and-rules.md#assignments-and-deadlines).

| Assignment | Deadline | What you hand in |
|---|---|---|
| EX1 — Backend | Mon 9 Nov 2026 | [Tested backend with persistent data](guides/assignments-and-rules.md#ex1) |
| EX2 — Frontend plus backend | Mon 30 Nov 2026 | [Tested browser flow integrated with EX1](guides/assignments-and-rules.md#ex2) |
| EX3 — Complete product | Mon 11 Jan 2027 | [Complete product, live demo and English-narrated recording](guides/assignments-and-rules.md#ex3) |
| Open-source evidence | Mon 11 Jan 2027 | [Three qualifying merged upstream PRs per student](guides/assignments-and-rules.md#open-source-contribution-rule-and-evidence) |

<a id="three-service-product-requirements" name="three-service-product-requirements" href="guides/assignments-and-rules.md#three-service-product-requirements">Product requirements</a> ·
<a id="ex3-recorded-demo-in-english-required" name="ex3-recorded-demo-in-english-required" href="guides/assignments-and-rules.md#ex3-recorded-demo-in-english-required">EX3 recording checklist</a> ·
<a id="working-method-ai-use-assessment-and-reproducibility" name="working-method-ai-use-assessment-and-reproducibility" href="guides/assignments-and-rules.md#working-method-ai-use-assessment-and-reproducibility">AI, grading and reproducibility</a>

<a id="open-source-contribution-rule-and-evidence" name="open-source-contribution-rule-and-evidence" href="guides/assignments-and-rules.md#open-source-contribution-rule-and-evidence">Open source</a>:
<a id="qualifying-repositories" name="qualifying-repositories" href="guides/assignments-and-rules.md#qualifying-repositories">&gt;10,000 GitHub stars when you open the PR</a>;
<a id="what-counts-as-merged" name="what-counts-as-merged" href="guides/assignments-and-rules.md#what-counts-as-merged">opened ≠ merged</a>.
<a id="evidence-table" name="evidence-table" href="guides/assignments-and-rules.md#evidence-table">Seven fields per PR</a> ·
<a id="contribution-etiquette" name="contribution-etiquette" href="guides/assignments-and-rules.md#contribution-etiquette">Contribution etiquette</a>

## Calendar and 13-meeting schedule

Ten planned lectures, then three flexible meetings.

| # | Date | Focus | Deliverable |
|---|---|---|---|
| 1 | Mon 19 Oct 2026, 18:00 | [Environment, Git, Docker and AI-assisted coding](lectures/01-environment-git-docker-ai.md) | Working setup; product sketch; 2–3 open-source candidates |
| 2 | Mon 26 Oct 2026 | [HTTP, FastAPI and Pydantic](lectures/02-http-fastapi-pydantic.md) | Tested CRUD API |
| 3 | Mon 2 Nov 2026 | [Persistence and your first upstream PR](lectures/03-persistence-and-first-pr.md) | Persistent backend; **first upstream PR opened** |
| 4 | Mon 9 Nov 2026 | [Browser frontend](lectures/04-browser-frontend.md) | First end-to-end user flow; **EX1 due** |
| 5 | Mon 16 Nov 2026 | [Frontend reliability and testing](lectures/05-frontend-reliability-testing.md) | Usable interface; one automated product flow |
| 6 | Mon 23 Nov 2026 | [Pydantic AI agents](lectures/06-pydantic-ai-agents.md) | Small domain agent; **second upstream PR opened** |
| 7 | Mon 30 Nov 2026 | [The third service and its contract](lectures/07-third-service-contracts.md) | Full three-service flow; **EX2 due** |
| 8 | Mon 7 Dec 2026 | [Docker Compose](lectures/08-docker-compose.md) | One-command stack startup; **third upstream PR opened** |
| 9 | Mon 14 Dec 2026 | [Failures, evaluations and costs](lectures/09-failures-evals-costs.md) | Failure tests; small evaluation dataset with results |
| 10 | Mon 21 Dec 2026 | [CI, security and release](lectures/10-ci-security-release.md) | Release candidate with runbook |
| 11 | Mon 28 Dec 2026 | [Flexible: integration and upstream-review clinic](lectures/11-13-clinics-and-demos.md#meeting-11--integration-and-upstream-review-clinic) | Integrated stack; PR reviews followed up |
| 12 | Mon 4 Jan 2027 | [Flexible: demo rehearsal, troubleshooting and evidence review](lectures/11-13-clinics-and-demos.md#meeting-12--demo-rehearsal-troubleshooting-and-evidence-review) | Rehearsed English-narrated product recording and individual explanation; evidence table reviewed |
| 13 | Mon 11 Jan 2027 | [Final demos and individual technical discussion](lectures/11-13-clinics-and-demos.md#meeting-13--final-demos-and-individual-technical-discussion) | Live demo and English-narrated video; **EX3 and open-source evidence due** |

Why the first time differs, term dates and UTC conversions: [calendar notes](guides/learning-map.md#calendar-notes).

## Frequently asked questions

### Do I need a paid account, a cloud subscription or a GPU?

No; use a [free or manual route](guides/student-setup.md#choose-a-simple-route).

### My Git, SQL or shell skills are weak. Where do I start?

Start with the 10-minute [readiness check](guides/engineering-foundations.md#readiness-check).

### I am behind. What now?

Repair the [earliest failed checkpoint](guides/learning-map.md#when-you-are-behind); report installation, hardware or access barriers to the instructor early.

### Can I use AI tools?

Yes, from week 1; follow the [AI rules](guides/assignments-and-rules.md#working-method-ai-use-assessment-and-reproducibility).

### Where do I ask for help?

In the instructor's channel, use [PARD](lectures/01-environment-git-docker-ai.md#asking-for-help-the-pard-template) (problem, actions tried, result, desired), with secrets redacted.

**Official resources:**
<a id="official-resources" name="official-resources" href="https://www.hit.ac.il/students/calender/">HIT calendar</a> (Hebrew) ·
[FastAPI](https://fastapi.tiangolo.com/) · [Pydantic](https://pydantic.dev/docs/validation/latest/) · [Pydantic AI](https://pydantic.dev/docs/ai/overview/) ·
[Docker Compose](https://docs.docker.com/compose/) · [uv](https://docs.astral.sh/uv/) · [pytest](https://docs.pytest.org/) ·
[Streamlit](https://docs.streamlit.io/) · [Playwright for Python](https://playwright.dev/python/) ·
[Contributing on GitHub](https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-a-project).
Lecture tool versions were verified in October 2026; `uv.lock` pins yours.

**Earlier course material** (reference only; current rules and lectures prevail):
<a id="earlier-course-material" name="earlier-course-material" href="old/class-ix-course-notes.pdf">Class IX notes</a> · [Slides (2022)](old/slides-2022.pdf) · [Natalie's notes](old/natalie-notes.pdf)

<!-- {% endraw %} -->
