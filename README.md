# EASS · Class X — Course guide

<!-- {% raw %} -->

- **Course:** Engineering of Advanced Software Solutions (EASS), Class X, at HIT
- **Semester:** A, 2026–2027 (<span lang="he">תשפ״ז</span>)
- **Instructor:** Yossi Eliaz
- **Meetings:** Mondays at 16:00 Israel time (Asia/Jerusalem) on Zoom; the first meeting, on 19 October, starts at 18:00. The link is provided by the instructor
- **Required stack:** FastAPI, Pydantic, Pydantic AI, Docker
- **Course website:** [Lectures, guides, labs and assignments](https://eass-part-a-2026-x.github.io/lecture-notes/)
- **Course PDF:** [every page in one PDF](https://eass-part-a-2026-x.github.io/lecture-notes/EASS-Class-X-course.pdf), rebuilt on each update

In this course you build, test, run, debug, and explain a useful full-stack application, and you contribute accepted changes to established open-source projects.

**Build with agents; learn to build agents.** Use a coding assistant to investigate, implement, and verify small changes throughout the course. From Lecture 6, engineer an agent inside your product too. The [agent-driven engineering guide](guides/agent-driven-development.md) connects both practices; the [software factory lab](guides/software-factory-lab.md) follows a work order through a failed build, repair, review, and delivery.

**On this page:** [Start here](#start-here) · [Calendar](#calendar-and-13-meeting-schedule) · [Product](#three-service-product-requirements) · [Assignments](#assignments-and-deadlines) · [Open source](#open-source-contribution-rule-and-evidence) · [Working method](#working-method-ai-use-assessment-and-reproducibility) · [FAQ](#frequently-asked-questions) · [Resources](#official-resources) · [Earlier material](#earlier-course-material)

## Start here

1. **Set up before class:** complete **Part A** of [Student setup](guides/student-setup.md#part-a-before-the-first-meeting) for Windows/WSL, macOS or Linux, including **your own free GitHub account with a verified email** and GitHub CLI login. Part B happens at the end of Lecture 1. No paid GitHub or AI plan is required.
2. **Understand the path:** read the [learning map](guides/learning-map.md). Not sure your basics are solid? Take the 10-minute [readiness check](guides/engineering-foundations.md#readiness-check). Use [engineering foundations](guides/engineering-foundations.md) to repair prerequisite gaps and [models and AI literacy](guides/models-and-ai-literacy.md) to choose and verify an assistant/model. Look up commands, ports, status codes and terms on the [reference card](guides/reference-card.md).
3. **Prepare for the first meeting:** read [Lecture 1's Before you start](lectures/01-environment-git-docker-ai.md#before-you-start) the evening before. If a check fails, bring one precise blocker written as PARD.
4. **Plan your product:** read the [three-service requirements](#three-service-product-requirements) and [assignment deadlines](#assignments-and-deadlines). You grow the same product through EX1, EX2 and EX3. Use [Submission evidence](guides/submission-evidence.md) to rehearse what each hand-in demonstrates.
5. **Start the open-source track early:** check the [qualifying-project rules](#qualifying-repositories). Each student needs three merged PRs; finding suitable projects and waiting for reviews takes time.

### Reading map

These guides support the lectures. Student setup and the learning map are required; the reference card collects the commands, ports, status codes and terms you look up most; submission evidence organizes the existing assignment criteria. Use the remaining guides as bridges or optional depth when needed. The PDF is a reference book, not a weekly cover-to-cover reading assignment.

| Guide | Status | When to use it |
|---|---|---|
| [Student setup](guides/student-setup.md) | *Required* | Part A before Lecture 1; Part B at the end of Lecture 1 |
| [Learning map](guides/learning-map.md) | *Required* | In week 1, then its row for each class |
| [Reference card](guides/reference-card.md) | *Reference* | Whenever you need a command, a port, a status code or a term; each row links to where the course teaches it |
| [Submission evidence](guides/submission-evidence.md) | *Submission reference* | Before you hand in EX1, EX2 and EX3, to check that your repository shows what the assignment asks for |
| [Engineering foundations](guides/engineering-foundations.md) | *Bridge when stuck* | Its readiness check before Lecture 1; later, one section whenever a lecture's prerequisite check fails |
| [Models and AI literacy](guides/models-and-ai-literacy.md) | *Bridge when stuck* | When you choose a coding assistant or a model, and before Lecture 6 |
| [Agent-driven engineering](guides/agent-driven-development.md) | *Optional depth* | With your first tasks for a coding assistant (Lecture 1), and again when you build your own agent (Lecture 6) |
| [Software factory lab](guides/software-factory-lab.md) | *Optional depth* | Parts A and B after Lecture 2 or 3, Part C after Lecture 7, again with Lecture 10: follow one small change from a written request through a failed build, a fix, review and delivery |
| [FactoryOps and the Metamachine](guides/factoryops-metamachine.md) | *Optional depth* | After your required product works: distinguish the product, software factory, Mission Control, and the platform; test evidence and authority boundaries |
| [Local inference](guides/local-inference.md) | *Optional depth* | Before Lecture 6, to see how a model turns your text into an answer and how your AI service can use a model on your own computer; again in Lecture 9 for its measurements. Experiments that need strong hardware stay optional |
| [Model APIs and decisions](guides/model-apis-and-decisions.md) | *Optional depth* | With Lecture 2 for the vocabulary; with Lectures 6–9 to decide whether plain code, a small classifier or a language model should handle a request, and to test that choice offline |
| [Visual inference engineering](guides/inference-engineering.md) | *Optional depth* | With Lectures 6–10, when you want pictures of what makes a model answer faster or cheaper, and what each speed-up costs |
| [Agent sandboxes](guides/agent-sandboxes.md) | *Optional depth* | Its [Week 1 minimum](guides/agent-sandboxes.md#week-1-minimum) (five rules) before your first session with a coding assistant; the rest with Lectures 6, 8 and 10 |
| [Complete sandbox architecture](guides/ai-systems-03-environments-state-roadmap.md#complete-sandbox-architecture-from-silicon-to-product) | *Optional; not graded* | After Lectures 8–10 and the agent sandbox lab: in AI systems Part 3, connect hardware, guest execution, node services and fleet control with three diagrams |
| [Optional class: weights to verified work](guides/weights-to-verified-work.md) | *Optional; not graded* | After Lectures 6–9: connect browser games, native inference, training, Linux execution, an agent repair, and independent verification in a three-hour or 90-minute class (estimates); includes a model-free Python lab |
| [Manifests, skills and evals](guides/engineering-contracts.md) | *Optional depth* | With Lectures 8–10: for each configuration file you already use, who reads it and what actually stops a rule from being broken |
| [CLI-first agents](guides/cli-first-agents.md) | *Optional depth* | After Lectures 6–10: give an assistant one small command with predictable input and output before adding heavier tool connections |
| [Visual system walkthrough](guides/system-walkthrough.md) | *Optional depth* | With Lectures 3 and 7–10: follow one request through your services and database, then predict where it can fail |
| [Industry engineering studio](guides/industry-studio.md) | *Optional depth* | Alongside the weekly work, to practise joining an existing repository and shipping a small, verified change |
| [Systems reasoning clinics](guides/systems-reasoning.md) | *Optional depth* | After Lectures 7–9, for three questions: can a timeout create the same thing twice, why do users see failures when every service looks healthy, and is one successful agent run enough to release? |
| [Further study](guides/further-study.md) | *Optional depth* | Any time, never assessed: other course sites and the research behind this course's teaching methods |

*Optional depth* activities need no paid accounts and never replace the required lecture checkpoints.

**Want to see the complete reference running?** After Lecture 9, [reproduce the integrated reference](guides/system-walkthrough.md#reproduce-the-integrated-reference): assemble the printed code, run all three services, verify persistence and an AI outage, then trace the browser flow. It uses synthetic data and a deterministic model substitute, with no model account or GPU.

**Agent evaluation practice:** [End-to-end agent evaluations](lectures/09-failures-evals-costs.md#end-to-end-agent-evaluations) extends Lecture 9 with a Recipe Box task set, independent outcome checks, and repeated-trial metrics, inspired by [Vercel's guide](https://vercel.com/blog/agent-evals). Optional; no new assignment requirements.

## Calendar and 13-meeting schedule

Ten planned lectures come first, then three flexible meetings.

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

Notes, checked against the [HIT academic calendar](https://www.hit.ac.il/students/calender/) on 16 October 2026:

- HIT's term runs Sunday 18 October 2026 – Sunday 17 January 2027. Exams run 18 January – 19 February 2027, so Monday 18 January is not a class day.
- No Monday in the term is closed. The election holiday (Tuesday 27 October) and HIT's Hanukkah holiday (Sunday 6 December) fall on other days, so class on Monday 7 December runs as normal.
- HIT lists opening-event teaching breaks on 18–20 October, including 17:00–18:00, so the first meeting (Monday 19 October) starts at 18:00. Every other meeting starts at 16:00.
- Israel clocks go back on Sunday 25 October: the 19 October meeting (18:00 Israel time) is 15:00 UTC, and from 26 October 16:00 Israel time is 14:00 UTC. From abroad, convert from Asia/Jerusalem time for each date.

## Three-service product requirements

Choose one narrow domain, such as document analysis, recipe management, study planning, or a catalogue, and grow one product through every assignment.

Your product has three application services:

- **Backend:** a FastAPI HTTP API with Pydantic request and response validation, domain logic, persistent data, automated tests, and calls to the third service.
- **Frontend:** a browser-based UI that talks to the backend through its API, with meaningful workflows and clear loading, empty, and error states. React, Streamlit, or another suitable web framework is fine. A CLI alone is not enough, and the frontend never bypasses the backend to change its database.
- **Third service:** an independent application service with a clear contract. It holds your product's Pydantic AI functionality (structured extraction, analysis, recommendations, or domain assistance); the recommended form is a FastAPI service. The backend calls it over HTTP with validated inputs and outputs. An agent class inside the backend does not count, and the service need not execute generated code.

Data flows from user to frontend to backend to third service; only the backend touches persistent storage. You build the product individually or in a pair, and every student explains their own work.

A database, Redis, proxy, or monitoring container is infrastructure, not your third service. Three containers alone do not prove three application services.

<figure class="course-diagram course-diagram--wide">
  <div class="diagram-scroll" role="region" tabindex="0" aria-label="Three-service product diagram, scroll horizontally">
    <img src="assets/diagrams/home-three-services.svg" alt="Browser to frontend to backend to AI service; only the backend reads and commits the database; the frontend never calls the database or the AI service." width="960" height="400">
  </div>
  <figcaption><strong>Who calls whom, and who owns the data.</strong> Arrows point from the caller to the service it calls; ports are the course defaults. <span class="screen-only">On a narrow screen, scroll the diagram sideways.</span> <a href="assets/diagrams/home-three-services.svg">Open the diagram at full size</a>.</figcaption>
</figure>

<details markdown="1">
<summary>Text version of the diagram</summary>

1. **Browser** (the user's tab) **opens** the frontend's UI at port 8501.
2. **Frontend** (Streamlit, React, or another web framework) **calls** the backend's HTTP API at port 8000. With React, the UI code runs inside the browser, but it still calls only the backend.
3. **Backend** (FastAPI and Pydantic) validates every request, **reads and commits** the database, and **calls** the AI service over HTTP at port 8001 with validated input.
4. **AI service** (Pydantic AI) returns a candidate result. It never opens the database; the backend validates the candidate before anything is saved.
5. **Database** (for example, a SQLite file on a Docker volume) belongs to the backend alone.
6. **Not allowed:** the frontend reading or writing the database directly (it would bypass validation), and the frontend calling the AI service directly (the backend always sits in between).
7. **Not a third service:** a database, Redis, proxy or monitoring container is infrastructure.

</details>

Scope and safety:

- Docker Compose is the required way to run all three services. Add infrastructure only when you can justify it.
- SQLite is enough; PostgreSQL is allowed. Data must survive your documented restart procedure.
- Redis, Kubernetes, cloud hosting, JWT, and multiple database engines are optional. You need neither AWS Educate nor any paid account; a free local model (for example, through Ollama) works for real runs.
- Apply input validation, secret management, appropriate permissions, and access controls wherever your domain needs them.

## Assignments and deadlines

Deadlines are at 23:59 Israel time on the dates below. Submit through the submission channel provided by the instructor.

**Project repository (required):** keep your course product in the [EASS-PART-A-2026-X organization](https://github.com/EASS-PART-A-2026-X), the same organization that owns these lecture notes. Submit its URL in the form `https://github.com/EASS-PART-A-2026-X/<your-product>` for EX1, EX2 and EX3; grow the same repository throughout the course. Each student uses their own GitHub account to contribute. Follow the [organization access steps](guides/student-setup.md#join-the-course-organization) before creating it, agree a unique product repository name with the instructor, and confirm grader access. Keep product code in its own repository. Open-source contributions still go to the qualifying projects' upstream repositories.

| Assignment | Deadline | What you hand in |
|---|---|---|
| EX1 — Backend | Mon 9 Nov 2026 | CRUD API with Pydantic validation, persistent data, tests, a backend Dockerfile, and setup, run, and test instructions |
| EX2 — Frontend plus backend | Mon 30 Nov 2026 | Browser UI integrated with EX1: core flows, error states, one automated UI or integration flow, and reproducible run instructions |
| EX3 — Complete product | Mon 11 Jan 2027 | Three application services, Pydantic AI functionality, Docker Compose, persistent data initialization, automated and failure tests, basic CI, a small AI evaluation dataset with results, a live demo, **an English-narrated recorded product video**, and a short runbook |
| Open-source evidence | Mon 11 Jan 2027 | Three qualifying merged PRs, documented in your evidence table |

Both the application and the open-source requirement are mandatory.

### EX3 recorded demo in English (required)

Submit **one screen-recorded product demonstration with spoken English narration** per
project. Aim for **about five minutes (4-7 minutes is a useful target)**. The student(s)
must narrate their own engineering work; for a pair, both students must explain a
meaningful portion. Accents and production polish are not assessed. A webcam, commercial
screen recorder, expensive model, or professional editing are not required.

The recording must show **the actual running application**, not just slides, a mock-up,
a synthetic promotional animation, or a generated voice-over. Cover:

1. **Purpose and architecture:** what problem you solve, and the real frontend -> FastAPI
   backend -> separate Pydantic AI service path. Identify the backend as the only owner
   of persistent data.
2. **Working product:** use the browser to complete a meaningful workflow; demonstrate
   that saved state reaches the backend and persists, not just that a screen looks right.
3. **AI functionality:** show a request to the separate service and a validated result.
   State clearly whether the recording uses a real model or a deterministic test model.
4. **Failure and recovery:** deliberately show one relevant fault and its user-visible
   response, then restore the intended behavior.
5. **Verification:** show the final release tag or exact commit, green CI for that
   revision, one dated evaluation result, and one known limitation.

**Submit the video link in both the product README and the EX3 submission**, next to the
final revision (`v1.0.0` in the course rehearsal). A playable unlisted video or a
shared-drive recording is fine if a grader can open it without an access request.
Test the link signed out. Do not commit large media files, expose tokens or credentials,
or record other people's data; use synthetic data. This recorded demonstration
**supplements, rather than replaces**, the live final demonstration, reproducible
repository, tests, runbook, individual questions, or upstream PR evidence. Contact the
instructor directly for accessibility accommodations.

### Optional FactoryOps and the Metamachine

**Build the product. Build the factory. Run the factory. Run the platform.**

AI coding agents make the production process itself something engineers can build,
inspect, test and operate. The [FactoryOps teaching guide](guides/factoryops-metamachine.md)
distinguishes **two systems to build** (the customer product and the software factory
that proposes verified changes) from **two responsibilities to operate** (FactoryOps
/ Mission Control for oversight and decisions, and DevOps / platform for CI, runners,
sandboxes, caching, deployments and monitoring).

A factory can use a single bounded agent or a simple script. A visible dashboard is
optional; reliable evidence, observable failures and enforced approval boundaries
matter more than the number of agents. As an example, inspect the course's
[Solar System Machine](https://github.com/EASS-PART-A-2026-X/solar-system-machine/tree/a81083e),
but note its limitations: synchronized shared text is not proof of agreement, textual
`done` is not verification, and an agent-readable STOP message is not necessarily
an enforced process termination. The demo shows agents constructing a product, **not**
a universal constructor or a proven self-reproducing factory.

**This extension is entirely optional for EX3.** It adds no deadline, grade weight,
required fourth service, prescribed framework, or substitute for the three required
application services and three qualifying merged upstream PRs. Complete and narrate
the real product first; if you try FactoryOps, show one genuine work order, exact
candidate revision, independent check, bounded repair and human delivery decision.


## Open-source contribution rule and evidence

Each student needs at least three distinct pull requests (PRs) of their own accepted and merged into established open-source projects; credit is per student, not per team, and each PR counts for one student only. Size does not matter: documentation, typo fixes, examples, tests, bug fixes, and features all qualify once maintainers merge them.

### Qualifying repositories

- The official public upstream repository on GitHub, under an open-source license, of an established project with ongoing maintainer activity.
- More than 10,000 GitHub stars on the day you open the PR; exactly 10,000 is not enough.
- Not a fork, a classroom repository, a personal copy, or a repository created to satisfy this assignment.

All three PRs may go to one qualifying project or to several. The course publishes no list of eligible projects; you verify each candidate yourself, as [Lecture 1](lectures/01-environment-git-docker-ai.md) shows.

### What counts as merged

- **Counts:** the change reaches the project's main development branch (`main`, `master`, or a documented equivalent). Merge, squash, and rebase merges all count. An integration-branch merge counts only after you show the change later landed on the main development branch.
- **Does not count:** open PRs, approved but unmerged PRs, PRs closed or rejected without a merge, and merges that exist only in a fork.
- **Ask the instructor:** about a PR you opened before the term began.

The "PR opened" entries in the calendar are progress checkpoints; only merged PRs meet the requirement. Maintainers control acceptance, so start in week 1, follow up on reviews every week, and keep extra viable contributions going if a review stalls.

### Evidence table

In your product README, add one row per PR with these seven fields:

1. Student name and GitHub handle
2. Official repository
3. License URL
4. Star count and the date you checked it
5. PR URL
6. Contribution summary
7. Merge evidence showing the change on the main development branch

### Contribution etiquette

- Before you start, read the project's CONTRIBUTING guide and AI-use policy; some projects restrict AI-assisted work or outside PRs.
- Check for duplicates, reproduce the issue, keep the change focused, and run the project's tests.
- Write all maintainer-facing text yourself (issue comments, PR descriptions, review replies), and respond to reviews respectfully.
- Don't manufacture issues, spam maintainers, or split one change into artificial PRs. Legitimate small fixes are fully acceptable.

## Working method, AI use, assessment and reproducibility

**AI assistants.** AI coding tools are allowed from week 1. You must understand and verify everything you submit. Your product README includes a short AI-use note: the tools you used, the help you received, and the checks you performed. Prompt logs are not needed.

**AI use at a glance.** This table restates the rules on this page; it adds none.

| | What it means for you |
|---|---|
| **Encouraged** | Using an assistant from week 1 to investigate, implement and verify changes. |
| **Required** | Understanding and verifying everything you submit. A short AI-use note in your product README (tools, help received, checks performed). Explaining your own work individually. Writing all maintainer-facing text yourself. Reading each upstream project's CONTRIBUTING guide and AI-use policy before you start (some restrict AI-assisted work). |
| **Not OK** | Submitting work you cannot explain. Letting an assistant write your PR descriptions, issue comments or review replies. |
| **Recommended setup** | Keeping secrets and private user data out of Git, and automated tests that make no paid API calls (deterministic substitutes such as `TestModel`), as listed under "What a grader does" below. |

Practice the [work-order → candidate → verification loop](guides/agent-driven-development.md#the-development-loop) with the assistant available to you, such as Codex, Claude Code, or OpenCode. The guides add formative exercises and optional framework comparisons; assignment requirements, deadlines, and grading stay as stated here. No particular commercial coding assistant or orchestration framework is required.

**Assessment.** Assessment covers working behavior, understandable design, tests, reproducibility, documentation, contribution evidence, and your individual understanding. You individually explain your own product work and each of your contributions, including how you verified them, even if you build in a pair.

**What a grader does.** A grader clones your repository, configures the documented settings, runs the stack, exercises the frontend, runs the tests, and inspects the important failure cases. To make that path work, the recommended setup is:

- `docker compose up --build` starts the stack after the documented setup.
- Dependency manifests and lockfiles (`pyproject.toml`, `uv.lock`) are committed.
- `.env.example` lists every setting without real credentials. Secrets and private user data never reach Git.
- The database initializes itself, and data lives in persistent storage.
- Each service reports health or readiness, for example at `GET /health`.
- The README gives the exact test command for each service.
- Automated tests make no paid API calls; they use deterministic substitutes such as Pydantic AI's `TestModel`.
- Separate instructions explain how to run with a real model.

## Frequently asked questions

### Do I need a paid account, a cloud subscription or a GPU?

No. Every required step works with free tools: Docker Desktop is free for education use, automated tests use offline fakes such as `TestModel`, and a free local model (for example, through Ollama) works for real runs. If an AI tool asks for payment, switch to another [route in Student setup](guides/student-setup.md#choose-a-simple-route) or to the manual route.

### My Git, SQL or shell skills are weak. Where do I start?

Take the [readiness check](guides/engineering-foundations.md#readiness-check) in [Engineering foundations](guides/engineering-foundations.md). Each check that fails links to a short repair section, and each lecture's "Before you start" says which section it needs.

### I am behind. What now?

Follow [When you are behind](guides/learning-map.md#when-you-are-behind) in the learning map: find the earliest checkpoint that fails, repair it, and only then add the next layer. Tell the instructor early if installation rights, hardware or access block you.

### Can I use AI tools?

Yes, from week 1, under the rules in [AI use at a glance](#working-method-ai-use-assessment-and-reproducibility): you must understand and verify everything you submit, keep a short AI-use note, and write all maintainer-facing text yourself.

### Where do I ask for help?

In the channel the instructor provides. Write your question as [PARD](lectures/01-environment-git-docker-ai.md#asking-for-help-the-pard-template) (problem, actions, result, desired), with secrets redacted, and include what you already tried.

## Official resources

- [HIT academic calendar](https://www.hit.ac.il/students/calender/) (Hebrew)
- [FastAPI](https://fastapi.tiangolo.com/) · [Pydantic](https://pydantic.dev/docs/validation/latest/) · [Pydantic AI](https://pydantic.dev/docs/ai/overview/)
- [Docker Compose](https://docs.docker.com/compose/) · [uv](https://docs.astral.sh/uv/) · [pytest](https://docs.pytest.org/)
- [Streamlit](https://docs.streamlit.io/) · [Playwright for Python](https://playwright.dev/python/)
- [Contributing to a project on GitHub](https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-a-project)

Tool versions in the lecture pages were verified in October 2026; your `uv.lock` pins the versions you actually use.

## Earlier course material

Archived PDFs from earlier runs, for reference only; where they differ, this guide and the lecture pages apply: [Class IX course notes](old/class-ix-course-notes.pdf) · [Slides (2022)](old/slides-2022.pdf) · [Natalie's notes](old/natalie-notes.pdf)

<!-- {% endraw %} -->
