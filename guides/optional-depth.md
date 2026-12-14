# Optional depth

<!-- {% raw %} -->

[Course home](../README.md) · [Learning map](learning-map.md) · [FactoryOps](#factoryops-metamachine)

*Optional · not graded* — **Should I repair the stack or measure it?**

<figure class="lesson-trace">
  <figcaption>Choose your next check</figcaption>
  <ol>
    <li>Run the core check.</li>
    <li>Choose a repair or one experiment.</li>
    <li>Return to your product.</li>
  </ol>
</figure>

Your stack works, but the model answers slowly.

**Predict first:** Now the AI service won't start. Would you still time the model?

<details markdown="1">
<summary>Check your prediction</summary>

No. Without a running service, the request never reaches the model.

</details>

[Repair the first failing checkpoint](learning-map.md#when-you-are-behind). If the stack works but lags, [measure one response](#local-inference).

**Explain after:** What result would bring you back to your product, and why?

Optional; not graded. Finish the current checkpoint first. No additional meeting, paid account or platform required. L1 means Lecture 1.

<details markdown="1" class="lecture-toc">
<summary>On this page</summary>

- [Build with an assistant](#build-with-an-assistant)
- [Choose and serve a model](#choose-and-serve-a-model)
- [Trace and verify a product](#trace-and-verify-a-product)
- [Beyond the syllabus](#beyond-the-syllabus)

</details>

## Build with an assistant

### Agent driven development

[Who checks the patch?](agent-driven-development.md) L1: write a [work order](agent-driven-development.md#one-work-order-template) and test the diff. L6: compare the [product loop](agent-driven-development.md#the-product-loop).

<details markdown="1">
<summary>Follow an agent</summary>

[Development loop](agent-driven-development.md#the-development-loop) · [Permissions](agent-driven-development.md#instructions-context-and-permissions) · [Trace review](agent-driven-development.md#from-trace-to-improvement) · [Frameworks](agent-driven-development.md#other-agent-frameworks-optional)

</details>

### Agent sandboxes

[Which writes are blocked?](agent-sandboxes.md) Before your first session, see [Setup safety](student-setup.md#permissions-privacy-and-cost) for the [Week 1 minimum](agent-sandboxes.md#week-1-minimum). L6, L8, L10: try the [disposable container](agent-sandboxes.md#disposable-container-lab), then [review its output](agent-sandboxes.md#review-and-release).

### Engineering contracts

[Who enforces a manifest?](engineering-contracts.md) L8–10: match each rule to its reader and test a violation.

### CLI first agents

[Did the command succeed?](cli-first-agents.md) After L6–10, test catalog output and exit status with Python alone.

### Software factory lab

[What actually shipped?](software-factory-lab.md) After L2 or L3, replay a failed build and fix locally (A), then commission a change (B). After L7, simulate an outage (C). L10: compare [Airflow delivery evidence](software-factory-lab.md#the-instructors-airflow-factory).

### FactoryOps Metamachine

[Who can approve delivery?](factoryops-metamachine.md) Once your product works, match receipts to revisions in the decision lab. Inspect [Solar System Machine at a81083e](https://github.com/EASS-PART-A-2026-X/solar-system-machine/tree/a81083e) and its [limits](factoryops-metamachine.md#the-solar-system-machine-an-honest-case-study): “done” isn't verification.

## Choose and serve a model

### Model APIs and decisions

[Code, classifier or generation?](model-apis-and-decisions.md) L2: [vocabulary](model-apis-and-decisions.md#the-names-describe-different-layers). L6–9: [Follow your class](model-apis-and-decisions.md#read-this-guide-by-class) and run [seven offline routing tests](model-apis-and-decisions.md#offline-lab-confidence-is-a-routing-input-not-permission). Hosted calls and GPUs are optional.

<details markdown="1">
<summary>Compare decisions and adapters</summary>

[System 1 and 2](model-apis-and-decisions.md#system-1-and-system-2-a-useful-analogy-with-limits) · [Same task across APIs](model-apis-and-decisions.md#the-same-task-across-apis) · [OpenAI](model-apis-and-decisions.md#openai-typed-extraction-through-responses) · [Claude](model-apis-and-decisions.md#claude-messages-is-a-different-contract) · [Pydantic AI](model-apis-and-decisions.md#pydantic-ai-one-application-type-different-adapters) · [Jev and OpenClaw](model-apis-and-decisions.md#jev-and-the-openclaw-case-study)

</details>

### Local inference

[Where does the wait begin?](local-inference.md) Before L6, trace [tokens](local-inference.md#the-path-from-text-to-tokens). L9: compare the [latency estimate](local-inference.md#latency-experiment) with [your measurements](local-inference.md#measure-and-diagnose). On limited hardware, use the synthetic examples; they aren't measurements.

<details markdown="1">
<summary>Connect a model</summary>

[Agent permissions](local-inference.md#connect-an-agent-without-changing-its-authority) · [AI service](local-inference.md#use-a-local-model-in-your-ai-service) · [Adapter boundary](local-inference.md#place-local-serving-behind-the-adapter-boundary) · [Host from Compose](local-inference.md#reach-a-host-model-server-from-compose)

</details>

### Inference engineering

[Is faster cheaper?](inference-engineering.md) L6–10: compare cost per success with invented numbers, no GPU needed.

## Trace and verify a product

### System walkthrough

[Did the write survive?](system-walkthrough.md) L3: trace the [commit](system-walkthrough.md#follow-the-commit-boundary). After L9, [reproduce the integrated reference](system-walkthrough.md#reproduce-the-integrated-reference): run three services, check persistence and an AI outage, then try the browser flow manually. Synthetic data, deterministic model substitute, no GPU or model account.

<details markdown="1">
<summary>L7–10 request path</summary>

[Services](system-walkthrough.md#read-the-service-map) · [Time budget](system-walkthrough.md#budget-time-across-the-whole-request) · [Failure diagnosis](system-walkthrough.md#diagnose-one-failure-at-a-time)

</details>

### Industry studio

[Can two edits collide?](industry-studio.md) Alongside weekly work, [read a repository](industry-studio.md#read-an-unfamiliar-repository), [test concurrent writes](industry-studio.md#lab-private-records-and-concurrent-edits) or [rehearse migration](industry-studio.md#evolve-data-without-losing-it).

### Systems reasoning

[Can a retry duplicate a save?](systems-reasoning.md) After L3 and L7, [test replay](systems-reasoning.md#one-intent-repeated-requests). After L8–9, [count user failures](systems-reasoning.md#count-the-user-outcome). Check Recipe Box outcomes independently across repeated trials in [L9 end-to-end agent evaluations](../lectures/09-failures-evals-costs.md#end-to-end-agent-evaluations), inspired by [Vercel](https://vercel.com/blog/agent-evals).

## Beyond the syllabus

### Weights to verified work

[What can the game agent see?](weights-to-verified-work.md) After L6–9, trace an observation and verify a repair in the model-free Python lab. Class estimates: three hours or 90 minutes condensed.

### AI systems 1

[What limits throughput?](ai-systems-01-model-and-serving.md) This three-part series follows one coding agent outside the EASS syllabus. After your Recipe Box milestones, simulate serving bottlenecks without GPUs.

### AI systems 2

[When is a rollout stale?](ai-systems-02-rl-and-rollouts.md) After Part 1, count updates during a patch attempt and check its rollout receipt locally.

### AI systems 3

[What survives a rewind?](ai-systems-03-environments-state-roadmap.md) After Part 2, rewind a simulated disk and check the external notification. After L8–10 and the [sandbox lab](agent-sandboxes.md#disposable-container-lab), trace the [complete sandbox architecture](ai-systems-03-environments-state-roadmap.md#complete-sandbox-architecture-from-silicon-to-product) across three diagrams. No infrastructure to install.

### Further study

[Which claim could you test?](further-study.md) Anytime: inspect [teaching research](further-study.md#how-this-course-was-designed). Once your product works, [test a conference idea](further-study.md#turn-a-conference-idea-into-evidence). Other courses' rules don't transfer.

<!-- {% endraw %} -->
