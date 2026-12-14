# Learning map: what to understand and demonstrate each week

<!-- {% raw %} -->

[Course home](../README.md) · [Class-by-class path](#the-class-by-class-path) · [Student setup](student-setup.md)

**Which track can't you finish on demand?**

<figure class="course-diagram course-diagram--first">
  <div class="diagram-scroll" role="region" tabindex="0" aria-label="Product and open-source tracks">
    <img src="../assets/diagrams/course-map.svg" alt="One product moves from build to demo while upstream pull requests move from discovery through review to merge." width="640" height="352">
  </div>
  <figcaption>Follow both tracks to their shared finish on the <a href="../assets/diagrams/course-map.svg">full-size course map</a>.</figcaption>
</figure>

<details markdown="1">
<summary>Text version of the diagram</summary>

Build, test and demonstrate one product. In parallel, find 2–3 qualifying upstream candidates in Lecture 1. Open your first, second and third pull requests (PRs) by Lectures 3, 6 and 8. Follow up weekly: review can lead to revision and another review before a merge.

Meetings 11–13 cover review, rehearsal and the final demonstration. Both tracks must finish: the complete product **and** evidence of at least three qualifying merges per student. See [Home for dates](../README.md#assignments-and-deadlines).

</details>

Your third pull request (PR) opens in week 8 and merges on time.

**Predict first:** If you open it just minutes before the deadline instead, can you count on that third merge?

<details markdown="1">
<summary>Check your prediction</summary>

No. You choose when to open a PR, but upstream maintainers decide when or whether to merge it. Review can take weeks. An open PR, even an approved one, is not a merge.

</details>

Compare the open-source checkpoints in [rows 1 and 3](#the-class-by-class-path).

**Explain after:** Without looking, why shortlist 2–3 projects in week 1, and what would prove that a contribution counted?

**Required in week 1:** read this map, then use one row each week. You'll build on basic Python to deliver one reproducible three-service product with a bounded AI feature. Check [Home for deadlines](../README.md#assignments-and-deadlines) and [Assignments and rules](assignments-and-rules.md) for what to submit and how it's assessed.

<details markdown="1" class="lecture-toc">
<summary>On this page</summary>

- [The class-by-class path](#the-class-by-class-path)
- [Calendar notes](#calendar-notes)
- [Your minimum weekly route](#your-minimum-weekly-route)
- [What is required and what is a choice](#what-is-required-and-what-is-a-choice)
- [How to read a lecture](#how-to-read-a-lecture)
- [When you are behind](#when-you-are-behind)
- [Individual understanding](#individual-understanding)
- [A repeatable study cycle](#a-repeatable-study-cycle)
- [Visual checkpoints](#visual-checkpoints)
- [Engineering studio and review criteria](#engineering-studio-and-review-criteria)
- [Choose the smallest useful AI system](#choose-the-smallest-useful-ai-system)
- [Verified reference checkpoints](#verified-reference-checkpoints)
- [Teaching references](#teaching-references)
- [Turn a conference idea into evidence](#turn-a-conference-idea-into-evidence)
- [Instructor pacing and readiness review](#instructor-pacing-and-readiness-review)

</details>

## The class-by-class path

| Class | Main engineering question | Evidence you should be able to explain | Preparation / setup | Due / open-source checkpoint |
|---|---|---|---|---|
| [1 — Workbench](../lectures/01-environment-git-docker-ai.md) | Which files, interpreter, process, and Git history am I using? | `/health` response, a reviewed practice PR, narrow product sketch | [Setup Part A](student-setup.md#part-a-before-the-first-meeting); [readiness check](engineering-foundations.md#readiness-check) | 2–3 open-source candidates |
| [2 — API](../lectures/02-http-fastapi-pydantic.md) | What may clients send, and what do they receive? | CRUD contract, meaningful 422/404 cases, isolated API tests | Bridge: [HTTP, JSON, and contracts](engineering-foundations.md#http-json-and-contracts) | — |
| [3 — Persistence](../lectures/03-persistence-and-first-pr.md) | What survives a restart, and who owns that state? | Unchanged API behavior, seed/restart tests, persistent Docker data | Bridge: [Tables, rows, and SQL](engineering-foundations.md#tables-rows-and-sql) | **first upstream PR opened** |
| [4 — Frontend](../lectures/04-browser-frontend.md) | Which process handles a click and sends each request? | Create/edit/delete flows, validation feedback, persisted result | Bridge: [HTTP, JSON, and contracts](engineering-foundations.md#http-json-and-contracts) | **EX1 due** (Mon 9 Nov 2026, 23:59) |
| [5 — Reliability](../lectures/05-frontend-reliability-testing.md) | What happens while loading, empty, failed, and successful? | Controlled HTTP-failure tests and one real browser flow | Bridge: [Tests with pytest](engineering-foundations.md#tests-with-pytest) | — |
| [6 — Agent](../lectures/06-pydantic-ai-agents.md) | What does the model propose, and what does code enforce? | Typed extraction, allowed tools, a retry trace, offline tests | Bridge: [tokens and context](models-and-ai-literacy.md#tokens-context-memory-and-retrieval) | **second upstream PR opened** |
| [7 — Services](../lectures/07-third-service-contracts.md) | How do independently running components agree and fail? | Three-service flow, consumer validation, timeout/outage behavior | Bridge: [Failure, retries, and asynchronous work](engineering-foundations.md#failure-retries-and-asynchronous-work) | **EX2 due** (Mon 30 Nov 2026, 23:59) |
| [8 — Compose](../lectures/08-docker-compose.md) | Can another machine start the same system? | Clean checkout startup, service DNS, health, persistent volume | Bridge: [Containers in one page](engineering-foundations.md#containers-in-one-page); [configuration](engineering-foundations.md#configuration-and-environment-variables) | **third upstream PR opened** |
| [9 — Evals](../lectures/09-failures-evals-costs.md) | How do you measure quality and bound a bad request? | Selective retry tests, budgets, dataset/evaluators, dated results | Bridge: [Tests, evaluations, and observability](engineering-foundations.md#tests-evaluations-and-observability) | — |
| [10 — Release](../lectures/10-ci-security-release.md) | What evidence and controls make a release reviewable? | Green CI, clean-checkout run, security controls, tag and runbook | Bridge: [A release has a data lifecycle](engineering-foundations.md#a-release-has-a-data-lifecycle) | — |
| [11 — Integration clinic](../lectures/11-13-clinics-and-demos.md#meeting-11--integration-and-upstream-review-clinic) | Where is the first broken boundary? | A reproduced blocker, targeted repair, upstream-review next steps | Your earliest failing checkpoint, written as PARD | PR reviews followed up |
| [12 — Rehearsal](../lectures/11-13-clinics-and-demos.md#meeting-12--demo-rehearsal-troubleshooting-and-evidence-review) | Can someone else repeat the demonstration? | Fresh-clone rehearsal, English-narrated video draft, failure recovery, checked contribution evidence | A fresh clone that starts from your README | evidence table reviewed |
| [13 — Demonstration](../lectures/11-13-clinics-and-demos.md#meeting-13--final-demos-and-individual-technical-discussion) | Can you operate and explain the product you submit? | Live demo, English-narrated product video, individual answers, verified merged PRs | Your video link, rehearsed demo and evidence table | **EX3 and open-source evidence due** (Mon 11 Jan 2027, 23:59) |

Use the [Home calendar](../README.md#calendar-and-13-meeting-schedule) for meeting dates and checkpoints. All [deadlines](../README.md#assignments-and-deadlines) are at 23:59 Israel time. Class 7's three-service flow is a learning milestone; [EX2](assignments-and-rules.md#ex2) covers the browser and backend, not AI. Open a row's bridge only if the prerequisite check fails.

<figure class="course-diagram course-diagram--wide">
  <div class="diagram-scroll" role="region" tabindex="0" aria-label="Semester tracks diagram, scroll horizontally">
    <img src="../assets/diagrams/home-semester-tracks.svg" alt="Thirteen Monday meetings with three lanes: the product's stages, the EX1, EX2 and EX3 deadlines, and the open-source checkpoints." width="960" height="466">
  </div>
  <figcaption><strong>Match each product stage to its deadline and the open-source checkpoint alongside it.</strong> <span class="screen-only">On a narrow screen, scroll the diagram sideways.</span> <a href="../assets/diagrams/home-semester-tracks.svg">Open the diagram at full size</a>.</figcaption>
</figure>

<details markdown="1">
<summary>Text version of the diagram</summary>

Thirteen Monday meetings, 19 October 2026 to 11 January 2027. Meetings 1–10 are lectures; 11–13 are flexible meetings.

- **Product:** backend (meetings 1–3), frontend (4–5), AI service (6–7), Compose, evaluations and CI (8–10), then clinics and the final demo (11–13).
- **Deadlines (23:59 Israel time):** EX1, the backend, on Monday 9 November (meeting 4); EX2, frontend plus backend, on Monday 30 November (meeting 7); EX3, the complete product, on Monday 11 January 2027 (meeting 13).
- **Open source:** 2–3 checked candidates at meeting 1; the first, second and third upstream PRs opened by meetings 3, 6 and 8; follow up on reviews every week; three merged PRs and their evidence due on Monday 11 January 2027 (meeting 13). An opened PR is a checkpoint only; only merged PRs count.

</details>

A PR on your own product repository is practice. Only [qualifying upstream merges](assignments-and-rules.md#open-source-contribution-rule-and-evidence) count.

## Calendar notes

Notes, checked against the [HIT academic calendar](https://www.hit.ac.il/students/calender/) on 16 October 2026:

- HIT's term runs Sunday 18 October 2026 – Sunday 17 January 2027. Exams run 18 January – 19 February 2027, so Monday 18 January is not a class day.
- No Monday in the term is closed. The election holiday (Tuesday 27 October) and HIT's Hanukkah holiday (Sunday 6 December) fall on other days, so class on Monday 7 December runs as normal.
- HIT lists opening-event teaching breaks on 18–20 October, including 17:00–18:00, so the first meeting (Monday 19 October) starts at 18:00. Every other meeting starts at 16:00.
- Israel clocks go back on Sunday 25 October: the 19 October meeting (18:00 Israel time) is 15:00 UTC, and from 26 October 16:00 Israel time is 14:00 UTC. From abroad, convert from Asia/Jerusalem time for each date.

## Your minimum weekly route

The PDF is a reference, not a weekly reading assignment. Use [one row](#the-class-by-class-path) and these five steps:

1. Run the previous completion check. If it fails, [repair the first broken checkpoint](#when-you-are-behind) and bring one PARD blocker.
2. Read the next Mission, run the prerequisite check and write your prediction before revealing the answer.
3. During and after class, follow the core demo and lab in your product, one checkpoint at a time.
4. Trigger one controlled failure, restore the behavior, rerun the completion check and explain it without an assistant.
5. Commit the working checkpoint. Follow up on upstream reviews weekly. Rehearse hand-ins with [Submission evidence](submission-evidence.md). Save extensions until the core check passes.

**Planning estimates:** steps 1–2 take about 10–30 minutes before class. Before Lecture 1, allow about 1–3 hours plus downloads for [Setup Part A](student-setup.md#part-a-before-the-first-meeting) and try the [readiness check](engineering-foundations.md#readiness-check). Lab time is separate: see “At a glance” and record blockers. The [student pilot](submission-evidence.md#a-student-setup-pilot) checks actual workload; estimates are not guarantees.

No tool substitutes for explaining the running process and Git revision (Lecture 1), distinguishing what the model proposes from what code enforces (6), measuring failure and quality (9) or verifying the released revision (10).

## What is required and what is a choice

Use this table to choose tools. [Assignments and rules](assignments-and-rules.md#assignments-and-deadlines) is the authority for each hand-in.

| Area | Required by the rules | Your choice |
|---|---|---|
| Stack | FastAPI, Pydantic, Pydantic AI, Docker and Compose | Editor and assistant (or none) |
| [Applications](assignments-and-rules.md#three-service-product-requirements) | Browser UI (not CLI alone) → backend → separate AI service over HTTP | Domain, AI task and web framework (React, Streamlit or another) |
| Persistence | Only the backend accesses persistent data | SQLite or PostgreSQL |
| Evidence | Automated and failure tests, basic CI, small AI evaluation dataset with results, live demo, English-narrated recording, short runbook | Model for real runs; a free local model suffices |
| Open source | At least three qualifying merged PRs per student; official upstream must have more than 10,000 stars on the day each PR opens | Projects (no course list) and contributions |
| Explanation | Individually explain your work and each contribution | Build alone or in a pair |
| Infrastructure | No extras required | Redis, Kubernetes, cloud hosting, JWT, Mastra, Airflow, RAG, FactoryOps or multi-agent orchestration |

[Student setup](student-setup.md) includes a manual route. [Models and AI literacy](models-and-ai-literacy.md) helps you compare tools. A particular assistant, skill package, MCP server or inference runtime is never a substitute for those outcomes.

**Check yourself:** which one of these is required: (a) Streamlit for the frontend, (b) PostgreSQL as the database, (c) a paid model API, (d) three merged upstream PRs?

<details markdown="1">
<summary>Check your answer</summary>

**(d).** Streamlit and PostgreSQL are allowed choices (React or another web framework and SQLite are fine too), and no paid account is ever required. The three merged PRs are mandatory, and only *merged* PRs count.

</details>

## How to read a lecture

In Lectures 1–10, try the opening prediction, then check “At a glance” for meeting times, workload and the result to demonstrate. Use the [weekly route](#your-minimum-weekly-route) to decide what to do next.

- **Preparing:** “Before you start” links each prerequisite to a repair. Use “Learning checkpoint” and “Concepts” to check your reasoning and [Engineering foundations](engineering-foundations.md) for unfamiliar terms.
- **Building:** in “Live demo”, follow one request through each changed file. Recipe Box is the example. In “Hands-on lab”, apply it to your own domain. The first list separates today's core, later work and optional extensions. Run intermediate checks rather than pasting everything at once.
- **Verifying:** “Break it on purpose” shows which check detects a fault. After recovery, use “Completion check” and try the quiz before revealing answers. Stretch goals never replace required behavior.

The pattern is **Predict → Run → Investigate → Modify → Make**. Compare your prediction to the run, answer “Investigate” questions about the cause, then change the behavior and build your version. Live demos reuse five labels: *State the contract* · *Make the smallest change* · *Observe the real result* · *Break it and watch the check fail* · *Restore, verify, commit*.

Run each command in the named directory. If a snippet says “excerpt”, “append” or “the parts that change”, don't replace the whole file. Keep a working Git checkpoint to inspect or undo edits.

## When you are behind

Find the earliest broken checkpoint. A frontend error may come from an unavailable backend, which may come from a missing database directory. Adding more generated frontend code does not repair that dependency.

1. Confirm the correct folder, environment, and command.
2. Run the smallest check at that boundary, such as `/health` or one failing test.
3. Write one sentence of hypothesis in a [debug log](engineering-foundations.md#debug-with-a-hypothesis) before you ask a person or an assistant. Read the relevant service's error, redact secrets, and use [PARD](../lectures/01-environment-git-docker-ai.md#asking-for-help-the-pard-template).
4. Ask a person or assistant for a targeted explanation or repair.
5. Restore the checkpoint before taking on a stretch goal.

Start at rung 1. Work on the first check that fails:

| Rung | Check | Passes when |
|---|---|---|
| 1. Tools | the [Verify](student-setup.md#verify) commands | each prints a version |
| 2. Backend | `curl http://localhost:8000/health` | `{"status":"ok"}` |
| 3. API contract | `uv run pytest` in `backend/` | all tests pass |
| 4. Durable data | Lecture 3's restart test | data survives a restart |
| 5. Frontend | open the UI and list records | records appear; failures show a message |
| 6. AI service | its tests with `TestModel` | all tests pass, no model call |
| 7. Whole stack | `docker compose up --build`, then `docker compose ps` | every service shows `healthy` |
| 8. Release | CI on your commit | green |

An unavailable model should not block ordinary API/UI work or deterministic tests. If installation rights, hardware, access, or a documented accommodation requires another route, contact the instructor early. Work with synthetic data while the environment is being resolved.

## Individual understanding

Be ready to trace one user action through your own code, explain a boundary, and defend a verification decision. You should be able to answer:

- What input caused the behavior, and where is it validated?
- Which process/function/tool ran next, with what permissions?
- Where is the authoritative state, and when is it committed?
- What can fail, and what does the user see?
- Which check detects that failure, and what does it leave unproven?
- What changed in the final diff, and why is it necessary?

Rate your own explanations with three levels. Aim for level 3 on your own code:

| Level | Your explanation… | Example: Lecture 2's `get_or_404` |
|---|---|---|
| 1. Narrates lines | reads the code aloud | "It checks if the id is in `store.rows`, raises `HTTPException`, otherwise returns the row." |
| 2. Names the purpose | says what the code is *for* | "It returns the stored recipe, or ends the request with 404." |
| 3. Purpose and the failure it prevents | adds what would go wrong without it | "…so every route answers a missing id with the same 404 and message, instead of crashing into a 500." |

These support the existing individual technical discussion. They apply whether code was typed manually, completed by an editor, or produced by a coding agent.

## A repeatable study cycle

Add retrieval practice to the [weekly route](#your-minimum-weekly-route). With five spare minutes after step 2, try two quiz questions before revealing answers. Listen for what you missed. During the demo, name the process, file, boundary and state; compare the result to your prediction. Afterward, update changed run instructions.

Keep the required AI-use note in your product README short: tools, help and verification. No prompt logs required. Keep task/model settings and dated results with evaluations.

<details markdown="1">
<summary>For difficult concepts, and why this cycle works</summary>

For difficult concepts, use a worked example, predict a small variation, then solve a fresh variation with the answer hidden. Return to it after a delay and explain the mechanism aloud. Try this with the [training/runtime data map](models-and-ai-literacy.md#a-visual-data-lifecycle) and [optional latency experiment](optional-depth.md#local-inference), then revisit them in Lectures 6 and 9.

This routine draws on the IES guide's [worked-example, graphics and retrieval recommendations](https://ies.ed.gov/ncee/wwc/PracticeGuide/1) and CMU's [goal-directed practice and feedback principles](https://www.cmu.edu/teaching/principles/learning.html), reviewed 17 October 2026. See [Teaching references](#teaching-references) for the primary research; this course has not run a study demonstrating a particular learning gain.

</details>

## Visual checkpoints

Start with the [SDLC feedback loop and 2023–2026 workflow comparison](../lectures/01-environment-git-docker-ai.md#sdlc-from-a-request-to-running-software). For each later lab, identify its input, its evidence and the next decision it supports. Agent assistance can change how you produce an artifact; it does not establish that the artifact is correct.

Use a diagram to make a prediction, then follow the code and run the relevant check. The picture explains a model of the system; it is not execution evidence. Cover the caption, trace one ordinary case and one failure, and name what the diagram leaves out.

<details markdown="1">
<summary>Twelve visuals to trace across the course</summary>

| When studying | Trace this visual | Explain without the assistant |
|---|---|---|
| Before class 1: your laptop | [Where each command runs](student-setup.md#where-each-command-runs) | Which terminal runs `uv`, `git` and `docker`, and how does your browser reach the server? |
| Class 1: Git | [Commits, branches, pull requests](../lectures/01-environment-git-docker-ai.md#git-and-github-commits-branches-pull-requests) | Where does a change live after you edit, stage, commit, and push it? |
| Class 2: the API | [Status-code pipeline](../lectures/02-http-fastapi-pydantic.md#fastapi-type-hints-do-the-work) | At which stage does a failing request stop: routing, validation, or your handler? |
| Class 3: durable state | [Database commit boundary (optional)](optional-depth.md#system-walkthrough) | What is still only a candidate, and what has been committed? |
| Classes 4–5: a usable UI | [Four request states](../lectures/05-frontend-reliability-testing.md#four-states-every-screen-needs) | Why are an empty response and a failed request different? |
| Class 6: the runtime agent | [Model proposal, tool execution, output checks](../lectures/06-pydantic-ai-agents.md#an-agent-is-a-loop-around-a-model) | Which code executes a tool and which check accepts the output? |
| Class 6: provider choice | [Application and model API boundaries](../lectures/06-pydantic-ai-agents.md#one-application-contract-several-provider-adapters) | Which contract stays yours when the selected provider changes? |
| Classes 7–8: service boundaries | [Compose service map](../lectures/08-docker-compose.md#networking-where-is-localhost) | Which process sends each HTTP call, and which URL can it resolve? |
| Class 9: usage and failure | [Token threshold counterexample](../lectures/09-failures-evals-costs.md#malformed-output-and-cost-limits) | Can already processed usage cross a configured threshold? |
| Class 9: routing quality | [Whole-system evaluation gate](../lectures/09-failures-evals-costs.md#evaluate-the-entire-routed-system) | Why does the cheaper candidate fail the predefined quality floor? |
| Class 10 and clinics: delivery | [Factory lifecycle and evidence (optional)](optional-depth.md#software-factory-lab) | Which revision was checked, and what delivery milestone was actually reached? |
| Model foundations and optional inference | [Training/runtime data map](models-and-ai-literacy.md#a-visual-data-lifecycle) and [latency experiment](optional-depth.md#local-inference) | What changes weights, what supplies context, and where does the request spend time? |

After tracing, run the lesson's completion check. No extra submission is required.

</details>

## Engineering studio and review criteria

Use this 25-minute formative routine on one small change during the existing lab: **specify, partition, implement and test, review, revise and explain**. It adds practice, not another submission or grading category.

<details markdown="1">
<summary>The five steps, with minutes</summary>

1. **Specify (4 minutes):** write the input, observable output, rejected inputs, and one invariant before asking an assistant to implement anything. An invariant is a condition that must remain true, such as "only the backend writes product records."
2. **Partition (4 minutes):** choose cases with different expected behavior. For a recipe title, consider valid text, an empty string, whitespace-only text, a missing field, `null`, and the wrong type. Derive expectations from your actual schema; do not assume whitespace is rejected unless the contract says so.
3. **Implement and test (8 minutes):** make the smallest change. Run a targeted check and the relevant regression checks. Record actual results, including failures; a generated test that was never executed is a proposal.
4. **Review (5 minutes):** a partner reads the diff and contract. Report one concrete observation with file/function, triggering input, expected and actual behavior, and a reproducer. If no defect is found, explain which property you checked and what remains uncertain. Keep review within the team's permitted collaboration rules.
5. **Revise and explain (4 minutes):** address the finding, rerun checks on the final revision, and explain one decision without the assistant. Save the commit and evidence together.

</details>

<details markdown="1">
<summary>Where to use the routine, and self-review questions</summary>

Suggested applications: class 2, API input partitions; class 3, seed/restart invariants; class 5, a loading or failure state; class 6, permitted agent tools; class 9, a held-out evaluation case; class 10, release evidence. For upstream work, follow that project's collaboration and AI policies instead of assuming this local routine is allowed.

| Self-review question | Evidence of readiness | Revise when… |
|---|---|---|
| Does it meet the contract? | Normal, boundary, and rejected-input cases have stated outcomes | Only the happy path is demonstrated |
| Can another person understand it? | Small diff, useful names, explanation of the changed behavior | The author cannot trace a request through the code |
| Do checks detect meaningful faults? | A controlled failure fails the intended check; the repair passes | Checks merely repeat implementation details or assert nothing |
| Are authority and failure bounded? | Validation, state ownership, permissions, timeouts, and user feedback are explicit | Model output is treated as permission or a timeout as proof of no effect |
| Can someone reproduce the result? | Final commit, commands, environment assumptions, and observed results are recorded | Evidence refers to an earlier revision or an unknown model configuration |

These are feedback criteria, not replacement marks. A student should be able to explain the evidence as well as produce it. An assistant can suggest cases and critique a diff; the student remains responsible for the contract and the observed result.

</details>

**Go deeper (optional):** After the core checkpoint, pick one [Systems reasoning clinic](optional-depth.md#systems-reasoning): test replay and outbox behavior with eight SQLite tests, count user failures, explore fan-out latency or audit repeated agent trials.

## Choose the smallest useful AI system

Read the design table below after Lecture 6, when its terms have meaning. The required project keeps its bounded AI feature and three-service architecture; the table is design literacy for choosing *how much* AI a problem needs.

<details markdown="1">
<summary>Optional design literacy, read after Lecture 6</summary>

Four terms first:

- **Abstention:** the system says "I cannot answer this" instead of guessing.
- **Retrieval recall:** of the documents that hold the answer, the share that the search step actually returns.
- **Slices:** subsets of evaluation cases (for example, Hebrew input, very long input) scored separately so an average cannot hide a failing group.
- **Handoff:** one agent passing a task to another, specialised agent.

There are several valid designs. State the user problem first, then choose a mechanism and a check.

| Your problem | A useful starting point | What to verify before adding complexity |
|---|---|---|
| Rules and fields are fully known | Ordinary Python and schema validation | Boundary cases and rejected inputs; a model may be unnecessary |
| The steps are known but text is messy | Fixed workflow with one structured model call | Field accuracy, abstention/error path, latency and budget |
| Answers need changing or private documents | Retrieval plus cited evidence | Retrieval recall, source freshness, access filtering **before** retrieval, and whether claims follow the source |
| The next action depends on intermediate results | One bounded agent with narrow tools | Allowed/denied actions, stop conditions, failures and final state |
| A single agent lacks a genuinely separate capability/context | Compare a specialist handoff with the single-agent baseline | Same tasks/budget; coordination errors, duplicated work and integration ownership |
| Repeated failures remain after fixing context/tools | Compare prompt optimization; consider training only with suitable data/resources | Separate development/check data, provenance, gains by slice, and operational cost |
| Remote inference is unavailable or unsuitable | Offline fake for control tests; optionally a local model for quality experiments | Hardware fit, license, structured output/tool support and task quality—not just tokens/second |

A framework packages choices; it does not decide the product contract. Learn the request/tool/state loop in [Lecture 6](../lectures/06-pydantic-ai-agents.md), compare [agent frameworks and harnesses](optional-depth.md#agent-driven-development), then measure one change in [Lecture 9's evaluation clinic](../lectures/09-failures-evals-costs.md#evaluation-clinic-audit-the-score). Do not introduce an orchestrator, vector database, queue, Kubernetes cluster, or second model merely to fill a technology checklist.

</details>

### Where API and model decisions enter the course

Start with [OpenAPI in Lecture 2](../lectures/02-http-fastapi-pydantic.md#openapi-describes-this-api-openai-is-a-different-name). In Lecture 6, [trace the adapter](../lectures/06-pydantic-ai-agents.md#one-application-contract-several-provider-adapters) and [choose code, classifier or model](../lectures/06-pydantic-ai-agents.md#code-a-quick-decision-or-deeper-reasoning). Check [which contract changed](../lectures/07-third-service-contracts.md#two-contracts-two-kinds-of-compatibility) in Lecture 7 and [evaluate the whole route](../lectures/09-failures-evals-costs.md#evaluate-the-entire-routed-system) in Lecture 9.

For timings, evidence and the local model URL example, see [Model APIs and decisions (optional)](optional-depth.md#model-apis-and-decisions) → “Follow your class”.

After the core checks, choose at most one experiment: inspect an API example, run the seven-test offline policy lab or plan a real-model comparison if access permits. Hosted requests and GPU experiments are optional. Don't install every provider or runtime.

## Verified reference checkpoints

The complete Lecture 2, 3 and 6 examples, the Lecture 9 clinic checks and the industry-studio lab run on every change to these notes: ten API tests, twelve persistence tests, six agent tests, eight grader/gate/usage checks, and ten industry-studio checks pass (46 total). So the code you read there actually ran. It does not prove that a real model, a browser or your deployment works; each lecture's completion check covers that for your product.

<details markdown="1">
<summary>For maintainers: run the course checks</summary>

The course repository automatically executes three complete reference checkpoints and the standalone exercises below on every pull request and publication:

- **Lecture 2:** the ten API tests covering CRUD, rejected input, pagination, partial updates, and test isolation.
- **Lecture 3:** the unchanged API tests plus file-backed restart and idempotent-seed checks.
- **Lecture 6:** six deterministic agent tests covering the endpoint, validation retry, structured output, and domain tools. Real model requests are disabled by the test fixture.
- **Lecture 9:** six standard-library checks of the [evaluation clinic](../lectures/09-failures-evals-costs.md#evaluation-clinic-audit-the-score), plus two [usage-counter checks](../lectures/09-failures-evals-costs.md#malformed-output-and-cost-limits) showing a blocked next step and an observed token overrun. No provider calls are made.
- **Industry studio:** ten SQLite checks, including denied access, stale writes, inert SQL-looking input, and two concurrent writers on separate connections. This is an optional storage lab, not a new complete HTTP application.

The verifier copies code directly from the lecture text into temporary projects, follows the printed continuation/import instructions, and runs tests, lint, and formatting. It uses Python 3.14 and committed dependency versions. There is no separate example implementation to drift away from what students read. The inference visualization separately has nine Node checks covering its arithmetic, input boundaries and static worked-example consistency; it does not measure a real model.

From the root of a clone of **this course-notes repository** (not your product):

```bash
uv run --locked .github/scripts/check_examples.py
```

The first run downloads the pinned Python dependencies. Expected: ten API tests, twelve persistence tests, six agent tests, eight grader/gate/usage checks, and ten industry-studio checks pass (46 total), followed by lint/format checks. The temporary projects are removed afterwards. When reporting a problem, include the lecture link, dependency versions, exact command, and redacted error.

</details>

**Go deeper (optional):** The calculator's tests check arithmetic, not real model speed. With Lectures 6–10, use the ten diagrams and worked examples in [Visual inference engineering](optional-depth.md#inference-engineering) to pick an optimization and a measurement.

## Teaching references

[Further study (optional)](optional-depth.md#further-study) links the research behind these routines and compares AI policies at MIT and Stanford, whose courses inspired some activities. This course is not affiliated with MIT or Stanford, and those syllabi do not change its prerequisites, assignments, calendar, or assessment.

## Turn a conference idea into evidence

Once the core product works, pick one claim from a talk. Use [Further study (optional)](optional-depth.md#further-study) to turn it into one small, checkable experiment.

## Instructor pacing and readiness review

Notes for the instructor; students can skip this section.

<details markdown="1">
<summary>For instructors: pacing, peer instruction and formative check-offs</summary>

Treat each live demonstration as checkpoints with pauses, not one long paste. For each class, identify the essential user behavior, one failure to demonstrate, and one explanation to hear from students. If the setup checkpoint fails for many students, resolve it before introducing the next layer.

The lectures' core sequence is setup → API → durable state → UI → tests → agent → service boundary → Compose → evaluations → release. Each class includes a learning checkpoint and a targeted bridge back to fundamentals. Meetings 11–13 consolidate those skills through diagnosis, rehearsal, and demonstration.

**Peer instruction on Zoom** (reuse a quiz question whose wrong options encode misconceptions):

1. Individual poll, no discussion.
2. If roughly 35–70% answer correctly, two-minute breakout pairs: "convince your partner".
3. Re-vote.
4. A student explains the answer.
5. Name the misconception behind each wrong option.

Below about 35% correct, re-teach first; above about 70%, give the explanation and move on.

**Formative random check-offs (Meetings 11–12, ungraded):** a partner picks a random commit from the student's product history and asks two question-bank items from [Meetings 11–13](../lectures/11-13-clinics-and-demos.md). The student answers without an assistant and records one "could not explain" item to revisit before Meeting 13. Grading is unchanged.

Offer advanced learners the existing stretch goals while keeping the shared completion check reachable. Verify changing installer, education-benefit, and model-catalog links before teaching. Treat vendor claims as hypotheses to test; keep the course's stack, deadlines, and contribution rules explicit.

</details>

<!-- {% endraw %} -->
