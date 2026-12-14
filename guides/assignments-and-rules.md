# Assignments and rules

<!-- {% raw %} -->

[Course home](../README.md) · [Learning map](learning-map.md)

**What changes with each hand-in?**

<figure class="course-diagram course-diagram--first">
  <div class="diagram-scroll" role="region" tabindex="0" aria-label="Product growth across assignments">
    <img src="../assets/diagrams/ex-growth.svg" alt="EX1: API and saved data. EX2 adds a browser. EX3 adds a separate AI service and Docker Compose." width="640" height="384">
  </div>
  <figcaption>Trace the tests for saved data, browser flow and AI through EX3’s live demo and English recording; open-source work runs in parallel. <a href="../assets/diagrams/ex-growth.svg">Open full size</a></figcaption>
</figure>

<details markdown="1">
<summary>Text version of the diagram</summary>

Keep one repository. EX1 tests that the API saves data. EX2 keeps that backend and adds a tested browser workflow. EX3 keeps both and adds a separate AI service, with Docker Compose running all three.

</details>

In this EX3 example, the frontend, backend and AI service run in separate containers.

**Predict first:** Replace only the AI service with a database container. Do three containers still meet the three-service rule?

<details markdown="1">
<summary>Check your prediction</summary>

No. Only two applications remain. A database can store a recipe, but it doesn't answer the backend's HTTP request to extract one from text.

</details>

[Due dates](../README.md#assignments-and-deadlines) · [What to submit](#assignments-and-deadlines) · [Video](#ex3-recorded-demo-in-english-required) · [Open source](#open-source-contribution-rule-and-evidence) · [AI and grading](#working-method-ai-use-assessment-and-reproducibility)

<details markdown="1" class="lecture-toc">
<summary>On this page</summary>

- [Three-service product requirements](#three-service-product-requirements)
- [Assignments and deadlines](#assignments-and-deadlines)
- [Open-source contribution rule and evidence](#open-source-contribution-rule-and-evidence)
- [Working method, AI use, assessment and reproducibility](#working-method-ai-use-assessment-and-reproducibility)

</details>

## Three-service product requirements

Choose one narrow domain, such as document analysis, recipe management, study planning or a catalogue. Build one product alone or in a pair. Each student explains their own work.

- **Frontend:** Build meaningful browser workflows with loading, empty and error states in React, Streamlit or another suitable web framework. A CLI alone is insufficient. Call only the backend API, never the database or AI service.
- **Backend:** Build a FastAPI HTTP API with Pydantic request and response validation, domain logic and automated tests. Only the backend accesses persistent data. It validates AI results before saving.
- **Third service:** Run Pydantic AI in a separate application (FastAPI recommended) for structured extraction, analysis, recommendations or domain assistance. Define a clear HTTP contract: the backend calls the service with validated inputs and checks its outputs. An agent class inside the backend does not count. Executing generated code is not required.

A database, Redis, proxy or monitoring container is infrastructure, not a third application service. Three containers alone do not prove three application services.

<figure class="course-diagram course-diagram--wide">
  <div class="diagram-scroll" role="region" tabindex="0" aria-label="Three-service product diagram, scroll horizontally">
    <img src="../assets/diagrams/home-three-services.svg" alt="Browser to frontend to backend to AI service; only the backend reads and commits the database; the frontend never calls the database or the AI service." width="960" height="400">
  </div>
  <figcaption><strong>Who calls whom, and who owns the data.</strong> Arrows point from the caller to the service it calls; ports are the course defaults. <span class="screen-only">On a narrow screen, scroll the diagram sideways.</span> <a href="../assets/diagrams/home-three-services.svg">Open the diagram at full size</a>.</figcaption>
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

- Docker Compose must run all three services. Justify any additional infrastructure.
- SQLite is enough; PostgreSQL is allowed. Data must survive your documented restart procedure.
- Redis, Kubernetes, cloud hosting, JWT, and multiple database engines are optional. You don't need AWS Educate, a paid account or a GPU. A free local model (for example, through Ollama) works for real runs.
- Apply input validation, secret management, appropriate permissions, and access controls wherever your domain needs them.

**Explain after:** Hide the diagram, trace the HTTP call a database cannot answer and name the separate evidence for an upstream merge.

## Assignments and deadlines

[Deadlines on Home](../README.md#assignments-and-deadlines) · [Rehearse with Submission evidence](submission-evidence.md)

**Project repository (required):** Each contributor [joins the organization](student-setup.md#join-the-course-organization) using their own GitHub account with a verified email. Agree a unique name with the instructor, create one product repository in [EASS-PART-A-2026-X](https://github.com/EASS-PART-A-2026-X) and confirm grader access. Submit the same URL through the instructor's channel for EX1, EX2 and EX3: `https://github.com/EASS-PART-A-2026-X/<your-product>`. Keep product code separate from these notes. Open-source PRs go to qualifying upstream repositories.

### EX1

Submit a FastAPI CRUD API with Pydantic validation, persistent data, automated tests and a backend Dockerfile. Document setup, run and test commands.

### EX2

Integrate a browser UI with EX1. Include core workflows, loading, empty and error states, one automated UI or integration flow, and reproducible run instructions. Lecture 7's three-service milestone does **not** make AI due for EX2.

### EX3

Submit the complete three-service product with Pydantic AI, Docker Compose, persistent data initialization, automated and failure tests, basic CI, a small AI evaluation dataset with results, a short runbook, a live demo and an English-narrated recording.

Course release convention for [Meeting 13](../lectures/11-13-clinics-and-demos.md#what-you-bring-2): tag `v1.0.0` on the exact commit with green CI, start from a clean clone of that tag and prepare for individual technical discussion.

Optional work (including FactoryOps and the Metamachine) adds no deadline, grade weight, required fourth service or prescribed framework and replaces neither the product nor upstream merges.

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

## Open-source contribution rule and evidence

Each student needs at least three distinct pull requests (PRs) of their own accepted and merged into established open-source projects; credit is per student, not per team, and each PR counts for one student only. Size does not matter: documentation, typo fixes, examples, tests, bug fixes, and features all qualify once maintainers merge them.

### Qualifying repositories

- The official public upstream repository on GitHub, under an open-source license, of an established project with ongoing maintainer activity.
- More than 10,000 GitHub stars on the day you open the PR; exactly 10,000 is not enough.
- Not a fork, a classroom repository, a personal copy, or a repository created to satisfy this assignment.

All three PRs may go to one qualifying project or to several. The course publishes no list of eligible projects; you verify each candidate yourself, as [Lecture 1](../lectures/01-environment-git-docker-ai.md) shows.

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

**AI assistants.** Coding assistants are allowed and encouraged from week 1. Working manually is fine; no particular commercial assistant or orchestration framework is required. The guides add formative exercises and optional comparisons; requirements and grading stay as stated on this page, and deadlines on Home. For practice, [check permissions](student-setup.md#permissions-privacy-and-cost), ask Codex, Claude Code or OpenCode for one small change, review the diff and test it yourself.

You must understand and verify everything you submit. Include a short AI-use note in your product README: tools used, help received and checks performed. Prompt logs are not needed. Follow the [upstream policy and authorship rules](#contribution-etiquette).

**Assessment.** Grading covers working behavior, understandable design, tests, reproducibility, documentation, contribution evidence, and your individual understanding. You individually explain your own product work and each of your contributions, including how you verified them, even if you build in a pair.

**What a grader does.** A grader clones your repository, configures the documented settings, runs the stack, exercises the frontend, runs the tests and inspects important failure cases. Recommended setup:

- `docker compose up --build` starts the stack after the documented setup.
- Dependency manifests and lockfiles (`pyproject.toml`, `uv.lock`) are committed.
- `.env.example` lists every setting without real credentials. Secrets and private user data never reach Git.
- The database initializes itself, and data lives in persistent storage.
- Each service reports health or readiness, for example at `GET /health`.
- The product README gives the exact test command for each service.
- Automated tests make no paid API calls; they use deterministic offline substitutes such as Pydantic AI's `TestModel`.
- Separate instructions explain how to run with a real model.

<!-- {% endraw %} -->
