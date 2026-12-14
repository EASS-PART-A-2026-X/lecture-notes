# Optional class: from weights to verified work

<!-- {% raw %} -->

[Course home](../README.md) · [Optional depth](optional-depth.md) · [Game lab](#game-control-and-observation-design)

*Optional · not graded* — **Is a game agent necessarily reading pixels?**

<figure class="lesson-trace">
  <figcaption>One move</figcaption>
  <ol>
    <li>The game updates positions.</li>
    <li>Code builds an observation.</li>
    <li>The model scores actions.</li>
  </ol>
</figure>

A game frame shows a target to the ship's right. The agent chooses `right`.

**Predict first:** Replace the frame with positions alone: ship at `50`, target at `80`, no shot. Does the agent need pixels to choose the same move?

<details markdown="1">
<summary>Check your prediction</summary>

No. The target is to the right of the ship because `80 > 50`. Code can read positions from game state, and the model can score a few labels without generating a sentence. To find out how it chose, inspect the input, allowed actions and execution path.

</details>

> **Optional; not graded:** a connected demonstration class after Lectures 6–9. The full route is about three hours, including a break; a shorter route is about 90 minutes. Both are estimates. It adds no meeting, deadline, paid account, model download, GPU, or assessment requirement. The required product still uses FastAPI, Pydantic, Pydantic AI, and Docker, with the backend owning persistence and calling the third application service over HTTP.

**The question:** what must we add to trained weights to obtain a useful, testable application? Start with a model playing a game, expose the computation behind one decision, then follow a code repair through tools, Linux, and an independent check.

<details markdown="1" class="lecture-toc">
<summary>On this page</summary>

- [Learning checkpoint](#learning-checkpoint)
- [Choose a teaching route](#choose-a-teaching-route)
- [How the projects fit](#how-the-projects-fit)
- [Read the game screenshot](#read-the-game-screenshot)
- [One prediction and its state](#one-prediction-and-its-state)
- [Native inference and the size illusion](#native-inference-and-the-size-illusion)
- [Training changes parameters](#training-changes-parameters)
- [Browser calculation with a tool](#browser-calculation-with-a-tool)
- [Game control and observation design](#game-control-and-observation-design)
- [Linux is an execution environment](#linux-is-an-execution-environment)
- [Make the agent loop visible](#make-the-agent-loop-visible)
- [Team lab](#team-lab)
- [Verification and recovery](#verification-and-recovery)
- [Transfer to your three-service product](#transfer-to-your-three-service-product)
- [Bare-metal finale](#bare-metal-finale)
- [Advanced kernel case studies](#advanced-kernel-case-studies)
- [Quick quiz](#quick-quiz)
- [Instructor preparation and fallbacks](#instructor-preparation-and-fallbacks)
- [Sources](#sources)

</details>

## Learning checkpoint

**You will be able to:** distinguish weights, model architecture, inference engine, agent loop, tools, and execution environment; explain one prediction and the state it reuses; repair a small program against fixed criteria; and identify which observations establish execution, authorization, or correctness.

**Before you start:** read Python functions and tests, use a terminal, and trace a request through the course's frontend → backend → AI service. Repair a gap with [engineering foundations](engineering-foundations.md), [local inference](local-inference.md), or [Lecture 6](../lectures/06-pydantic-ai-agents.md). Deep assembly knowledge is unnecessary.

## Choose a teaching route

The instructor demonstrates upstream systems on a prepared machine. Students can complete the core lab with Python 3.10+ and its standard library, without any model or network service.

| Elapsed | Estimate | Activity | Evidence to collect |
|---|---|---|---|
| 00–10 | 10 min | Game hook and predictions | Name the work between game state and action |
| 10–30 | 20 min | Component map and one prediction | Separate parameter data, engine, state, and authority |
| 30–50 | 20 min | Native llm.asm inference | Inspect executable and weights separately |
| 50–65 | 15 min | Training versus sampling | Observe a parameter update and a preserved checkpoint |
| 65–85 | 20 min | Browser Python and game | Compare computation paths and observations |
| 85–95 | 10 min | Break | Prepare the execution demo |
| 95–115 | 20 min | Linux in WebAssembly | Commands, files, process output, and exit status |
| 115–135 | 20 min | Agent repairs checkout code | Trace proposal, execution, patch, and tests |
| 135–160 | 25 min | Team lab | Reproducible patch and evidence |
| 160–172 | 12 min | Bare-metal and kernel cases | Distinguish continued execution from correctness |
| 172–180 | 8 min | Product transfer and exit ticket | Locate each responsibility in your product |

**Short route, about 90 minutes:** hook/map 10; inference 10; toy training 10; Python/game 15; Linux 10; repair 15; team application 10; bare-metal/kernel discussion 5; exit ticket 5. Assign the controlled observation experiment as optional self-study. These durations are estimates, not scheduled meeting times.

## How the projects fit

These projects illustrate different responsibilities. They are not a sequence of versions of one OS, and every engine does not accept every model package.

| Project | Responsibility | Useful question |
|---|---|---|
| [Qwen weights](https://huggingface.co/Qwen/Qwen3.5-0.8B) and [Unsloth GGUF](https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF) | Architecture/configuration and parameter data | Which architecture, tokenizer, and format does the engine support? |
| [llm.asm](https://github.com/alesha-pro/llm.asm) | Low-level native inference, a dedicated bootable system, and a separate small-model trainer | Which operations and runtime services have been implemented? |
| [Tesseracted LLM.OS](https://tesseracted.com/experiments-llm-os/) | Browser inference and an application using Python and game controls | What does the application compute before the model sees an observation? |
| [unkernel](https://github.com/pithings/unkernel) | Linux execution in WebAssembly with guest userspace | Which ISA, files, processes, and network capabilities are available? |
| [fx/libfx](https://fx.sh/docs/lib) | Model/tool interaction loop | Who validates, authorizes, invokes, records, and stops actions? |
| [lo0](https://lo0.web.app/) | Proposed integrated classroom demo, advertised with fx, unkernel, and Qwen3.5 | Does its current interface expose the workspace operations this lab needs? |

**Version note:** upstream documentation was reviewed on 29 November 2026. The lo0 attribution came from its supplied description; its actual wiring and controls were not independently inspected. Rehearse it or use the stated fallback. No upstream speed or safety claim below is presented as a measurement made by the course.

## Read the game screenshot

A supplied LLM.OS screenshot identifies `qwen3-0.6b-q4_k_m` and shows this trace:

| Visible field | Value in this screenshot | What it tells us |
|---|---|---|
| Model observation | `shot none, target right` | The model receives a prepared symbolic observation |
| Candidate labels | left, right, fire, wait | The application has a constrained action vocabulary |
| Displayed scores | left 10%, right 87%, fire 0%, wait 2% | Right has the largest displayed value in this state |
| Work counter | 1.9 of 6 tokens | The interface reports reuse of work for this trace |
| Timing fields | 14.8 ms each; 2/s | The screenshot shows two differently named timing quantities |

The screenshot is one observation, not a reproducible benchmark. Rounded percentages need not total exactly 100. The largest displayed value is not proof of a calibrated probability of success. Do not infer the dashboard's averaging window, total frame rate, or end-to-end latency from one image.

The page's explanation says there are separate Wasm modules for the game and inference; application code reads game memory and supplies a description before the model selects a button. The described controller does not need to interpret the displayed pixels.

<figure class="course-diagram course-diagram--wide">
  <div class="diagram-scroll" role="region" tabindex="0" aria-label="Game observation and action boundaries, scroll horizontally">
    <img src="../assets/diagrams/weights-game-observation.svg" alt="Application turns game state into an observation; the model scores four labels; the game applies the selected action." width="960" height="570">
  </div>
  <figcaption><strong>Where the game decision comes from.</strong> Geometry, model inference, and action execution are separate responsibilities. <span class="screen-only">On a narrow screen, scroll the diagram sideways.</span> <a href="../assets/diagrams/weights-game-observation.svg">Open the diagram at full size</a>.</figcaption>
</figure>

<details markdown="1">
<summary>Text version of the diagram</summary>

1. The game owns its current positions and shots.
2. Application code reads that state, computes relations, and supplies `shot none, target right`.
3. The inference engine uses compatible weights and prior state to score allowed labels.
4. Application code selects an action; the game applies the button and advances.
5. The next observation closes the control loop. A visible game is not evidence that the model reads pixels.

</details>

**Predict first:** would the model still make the same decisions if the page stopped converting positions into left/right relations?

<details markdown="1">
<summary>Check your prediction</summary>

It may perform differently because the task presented to it changed. Compare the same model and cases under raw and semantic observations, with fixed policy and output labels. Count invalid answers and difficult states separately. A different game score alone does not isolate the cause.

</details>

## One prediction and its state

Use the detailed [local inference explanation](local-inference.md#what-inference-actually-does) as a reference. The small model computation is:

```text
tokens = tokenize(text)
(scores, new_state) = engine(weights, tokens, previous_state)
next_token_or_action = select(scores, allowed_outputs)
```

For an attention layer, `Q = XWq`, `K = XWk`, and `V = XWv`. Attention forms weighted combinations of V using similarities between Q and K, with a causal restriction for next-token prediction. The projection matrices are parameters; computed Q/K/V and caches belong to a particular input.

**Prefill** processes the supplied prefix. **Decode** repeatedly selects and incorporates a new output token. Time to first token, output tokens per second, and completed tasks per second measure different work.

| State | What it stores | What changing it establishes |
|---|---|---|
| Weights | Learned parameters | A parameter file changed; investigate the update process |
| Token history | Input/output content | The next request can contain more context |
| KV cache | Reusable attention intermediates | Earlier computation can be reused |
| Recurrent state | Evolving state for recurrent layers | The forward computation has advanced |
| Filesystem snapshot | Files within a specified boundary | Those files can be restored |
| Agent log | Requests, actions, results, progress | A workflow can be inspected or resumed within its contract |

Qwen3.5-0.8B's model card describes recurrent Gated DeltaNet layers interspersed with attention. A KV cache is therefore only part of its inference state. llm.asm's documented native example targets Qwen3-0.6B; the two names do not imply interchangeable architecture or files.

**Predict first:** does a growing cache prove that the model is learning?

<details markdown="1">
<summary>Check your prediction</summary>

No. Show a parameter update driven by an objective and update rule to establish training. Conversation content and inference state can grow while weights stay unchanged.

</details>

## Native inference and the size illusion

The [Phase 1 documentation](https://github.com/alesha-pro/llm.asm/blob/main/01-qwen3-inference/README.md) reports a roughly 14.7 KB executable and a separate roughly 614 MiB Qwen3-0.6B parameter package. Measure actual files on a pinned checkout; the executable's disk size excludes weights, scratch memory, caches, and other runtime state.

On a prepared compatible x86-64 Linux host, inspect:

```bash
file build/asm-llm
wc -c build/asm-llm models/qwen3-0.6b-q8_0.asmbin
readelf -d build/asm-llm
./build/asm-llm -m models/qwen3-0.6b-q8_0.asmbin \
  -p "Describe one difference between data and code." -n 64 -t 2
```

Open `shared/tokenizer.asm`, `shared/matmul.asm`, and `shared/transformer.asm`. Explain responsibilities rather than reading assembly instructions line by line. The documented build needs NASM/binutils and appropriate CPU features; the one-time model conversion is a separate preparation step.

**Predict first:** if an engine is rewritten in a different language, must its learned behavior change?

<details markdown="1">
<summary>Check your prediction</summary>

Not necessarily. A compatible implementation can evaluate the same architecture and weights. Numerical paths, tokenization, templates, and decoding still need comparison. One identical answer is a smoke check, not universal equivalence.

</details>

For a rough storage model, N parameters at b bits need `N*b/8` bytes before scales and other overhead. Quantization affects representation; it does not remove the weights file. Benchmark one versus two threads only with the same prompt, model, output limit, settings, warm-up, and repeated trials. Report the actual machine and separate prefill/decode work.

## Training changes parameters

The separate [assembly Mini-GPT trainer](https://github.com/alesha-pro/llm.asm/blob/main/03-minigpt-train/README.md) illustrates forward computation, loss, backward computation, optimizer updates, checkpoints, and sampling. It is not training Qwen from scratch during this class.

Use that trainer on a rehearsed host, or run the included smaller example from the repository root:

```bash
python3 assets/labs/weights-to-work/tiny_lm.py train \
  --steps 400 --out /tmp/eass-toy-model.json
python3 assets/labs/weights-to-work/tiny_lm.py sample \
  --model /tmp/eass-toy-model.json --seed 7
```

This fallback really trains a 676-parameter character bigram model using standard-library Python. It is deliberately simpler than a Transformer. Find the update using `p[j] - indicator(j == target)` in the source. Sampling reads the resulting parameters and reports whether the saved file remained unchanged.

**Predict first:** if validation loss falls but samples remain poor, has training failed to do anything?

<details markdown="1">
<summary>Check your prediction</summary>

The objective may have improved while broad text quality remains limited. Check the actual objective, model capacity, corpus, and evaluation distribution. This example repeats a synthetic corpus, so its validation split tests narrow character statistics and does not demonstrate general language competence.

</details>

Do not promise a README's training speed on a different machine. Record your own loss and elapsed time. Compare weights before and after sampling to distinguish inference randomness from learning.

## Browser calculation with a tool

Open [Tesseracted](https://tesseracted.com/experiments-llm-os/) after preloading the chosen model. Compare the same question directly and through the documented Python route:

```text
What is 987654321 multiplied by 123456789?
```

```text
/python Calculate 987654321 * 123456789.
```

The independent integer result is `121932631112635269`. The direct reply can be correct; let the observation decide.

Record the reply, visible code or tool result if exposed, and elapsed time. Check that the generated program represents the requested calculation. A runtime can execute the wrong calculation correctly.

The page describes a Zig/Wasm inference engine that began as an llm.asm port, and a separate configured Pyodide Python sandbox. Its Python route is not an arbitrary Linux shell. Local inference also does not establish that every surrounding application feature is offline: the page documents an optional external search path.

**Checkpoint:** identify the model-produced text, the program actually executed, and the independently checked result. If the interface does not reveal one of these, mark it as unavailable rather than filling in an assumed trace.

## Game control and observation design

Run `/invaders`, then compare `/bricks` and `/bricks raw` if the current interface offers them. The author's explanation describes constrained label scoring and reuse of prior computation. This specialized control workload differs from generating arbitrary chat text.

Four useful design choices are the observation representation, allowed action vocabulary, reuse of unchanged computation, and evaluation distribution. Overall accuracy can hide failure on rare dangerous situations.

For a controlled optional exercise, use the supplied **original classroom fixture**, which is not a reproduction of the website's game:

```bash
python3 assets/labs/weights-to-work/policy_experiment.py fixtures
python3 assets/labs/weights-to-work/policy_experiment.py baseline
```

The fixture contains 12 situations in raw and semantic form. Its policy is: dodge a left threat by moving right and vice versa; dodging takes priority; otherwise move toward a target, fire if centered, and wait if absent. For raw data, `shot_x=null` means no threat, every non-null shot is threatening, and positions are compared with `ship_x`.

Give the same model one representation at a time and request only a JSON object mapping each case ID to left/right/fire/wait. Save the object to a scratch file, then:

```bash
python3 assets/labs/weights-to-work/policy_experiment.py evaluate \
  --answers /tmp/eass-actions.json
```

Hold the policy, cases, model, settings, output schema, and batching choice fixed. Compare overall rule agreement, threat-case agreement, invalid/missing output, and measured latency. The exact hand-coded baseline scores 12/12 by construction of this small contract; model scores must be measured.

**Explain after:** Why doesn't a correct move prove the model saw pixels? Find the functions in `policy_experiment.py` that build the two observations and check the proposed action against the rule.

Would plain code be preferable for this fully specified controller? What extra uncertainty or task richness would justify adding a model? Connect to [model APIs and decisions](model-apis-and-decisions.md).

## Linux is an execution environment

unkernel's documentation describes a Linux kernel compiled to Wasm and an emulated ARM64 userspace. It is a different layer from browser model inference. In a rehearsed guest terminal, run these separately:

```bash
uname -a
ps
printf 'EASS X\n' > /tmp/eassx.txt
cat /tmp/eassx.txt
test -f /tmp/definitely-missing-eassx-file
echo $?
```

The final nonzero status is useful tool evidence. Add a harmless short-lived process if time allows and observe it with `ps`. Check persistence only after establishing the actual session's storage configuration; a reload experiment is not guaranteed to preserve every filesystem.

**Predict first:** can an unchanged native llm.asm x86-64 executable run in this ARM64 Linux guest just because both expose Linux interfaces?

<details markdown="1">
<summary>Check your prediction</summary>

No. OS/API compatibility and instruction-set compatibility are separate. A compatible build, port, or additional emulation layer is needed. Likewise, compiling an engine to Wasm does not by itself supply Linux processes, sockets, or package management.

</details>

Use the existing [sandbox guide](agent-sandboxes.md) to state the execution contract: reachable files, credentials, network, process lifetime, resource budgets, persistence, and exported results. Browser containment and product tenant authorization address different boundaries.

## Make the agent loop visible

fx/libfx is one implementation to inspect; Pydantic AI remains the course's required product-agent framework. Framework comparison does not change the required stack.

```text
observe task and previous results
ask the model for a proposal
validate arguments and authorize the operation
execute the allowed tool within a budget
record the actual result
continue, stop, or independently check acceptance
```

This is teaching pseudocode, not copied library implementation. The [libfx tool documentation](https://fx.sh/docs/lib/tools) explicitly puts authorization inside the application's tool implementation. A permissive host does not become restrictive because a prompt says "be safe".

Use lo0 only if its current interface can load the scratch workspace and expose the needed operations. Do not invent upload controls or terminal shortcuts. An existing coding assistant on the same disposable workspace is a valid fallback. With no assistant available, a student can propose each action while another executes it; label that version a manual walkthrough.

Give the live repair a five-minute budget and at most three patch attempts. Preserve failures as observations. Show a known solution separately if needed, and verify that solution rather than relabeling an unsuccessful agent run as a success.

## Team lab

**Optional; not graded:** this 25-minute lab estimate is for practice, not an additional assignment. Teams of up to four take the roles contract author, operator, observer, and verifier. All repository tests and solutions are public learning material; they are not hidden assessment cases.

The lab lives in [assets/labs/weights-to-work](../assets/labs/weights-to-work/README.md). Copy the starter into a disposable directory:

```bash
checkout_dir=$(mktemp -d)
cp assets/labs/weights-to-work/starter/checkout.py "$checkout_dir/"
python3 assets/labs/weights-to-work/verify.py \
  --implementation "$checkout_dir" --stage v1
```

The starter intentionally fails six of seven public tests. It calculates the discount amount instead of the amount to pay. Read the contract first: integer cents, one basket-level discount, nearest-cent rounding with exact half cents rounded up, and an empty basket costing zero.

### Minutes 0–4: establish the contract

Predict the failing cases, then run the command. Explain why an empty basket passes accidentally. Record the command, path, and result.

### Minutes 4–12: repair with evidence

Edit only `$checkout_dir/checkout.py`, using an available coding agent or your own reasoning. Suggested prompt:

```text
Read the checkout contract and tests. Edit only checkout.py in
the supplied scratch directory. Use integer cents and the stated
rounding. Run the independent verifier before and after editing.
Preserve tests and dependencies. Report the diff, exact command,
actual exit status, and requirements not verified.
```

The verifier independently inspects the changed file and reruns the tests. Do not accept a successful-looking final message as the test result.

### Minutes 12–17: change a requirement

V2 adds input validation: `prices` must be a list of nonnegative exact integers; `discount_percent` must be an exact integer in [0,100]; booleans are rejected; invalid inputs raise ValueError, including invalid discounts on an empty basket. Add one edge case, then run `--stage v2`. The complete learning suite has 19 cases.

### Minutes 17–22: choose one comparison

Train and sample the tiny model; compare raw and semantic controller observations; or compare vague and precise repair prompts on separate clean copies with identical tests. Record unmeasured quantities as "unmeasured". One uncontrolled pair of runs does not establish a general improvement.

### Minutes 22–25: explain the result

Keep the patch, observed test output, and completed [evidence template](../assets/labs/weights-to-work/evidence_template.json). Another team should be able to rerun the command and understand the remaining uncertainty.

<details markdown="1">
<summary>Show a model answer</summary>

For valid inputs, calculate `sum(prices) * (100 - discount_percent)`, then return `(numerator + 50) // 100`. Validate the V2 domain before calculating. Round once after summing, not per item. The [public reference implementation](../assets/labs/weights-to-work/reference/checkout.py) passes all 19 cases. Passing this suite establishes agreement on those properties/cases, not universal correctness.

</details>

## Verification and recovery

| Claim | Suitable observation | What remains to establish |
|---|---|---|
| Model produced a proposal | Full output and configuration | Whether it represents the intended task |
| Tool ran | Actual command, status, stdout/stderr | Whether the result is correct |
| Patch meets the contract cases | Independent fixed tests and reviewed diff | Missing cases and broader behavior |
| Execution stayed authorized | Enforced capabilities and audit | Correctness of permitted work |
| Workflow resumed | Recorded state and recovery trace | Reconciliation of external effects |

**Predict first:** the worker uploads a report, crashes before recording success, and restores its local disk. Has the upload been undone?

<details markdown="1">
<summary>Check your prediction</summary>

No. Local rewind does not retract an external side effect. Reconcile the logical operation, use an appropriate idempotency key, and define retry behavior. See [systems reasoning](systems-reasoning.md) and [AI systems Part 3](ai-systems-03-environments-state-roadmap.md).

</details>

The included verifier runs trusted teaching code with ordinary process privileges. Its test-file hashes detect accidental changes during a run; they are not an adversarial sandbox or proof that a previously edited test matches an independent original. A real assessment must retain its acceptance criteria outside the writer's control.

## Transfer to your three-service product

Keep the required path: frontend → backend → Pydantic AI service; only the backend persists domain data. A database, model server, or generic worker does not become the required third application service just by running in a container.

| Responsibility | Where it belongs in the required product | Evidence |
|---|---|---|
| Capture a real user request | Frontend | Reproducible browser flow and clear states |
| Validate and authorize | Backend with Pydantic contracts | HTTP tests and access checks |
| Propose a structured domain result | Third service with Pydantic AI | Agent/service tests and evaluations |
| Accept and persist a result | Backend | Rejection cases, database checks, restart behavior |
| Execute generated code, if truly needed | Optional bounded tool adapter | Defined mounts, egress, budgets, and outcome checks |
| Build and release | Repository CI and runbook | Version-bound checks and observed deployment |

You do not need to add code execution to a structured extraction project. First ask what a model decides, what ordinary code calculates, what action is allowed, and what independent check establishes success.

**Completion evidence:** draw those responsibilities for your own product and identify one failure/recovery path. Connect product behavior to its verification/deployment factory and the shared execution platform; do not create extra services without a distinct application contract.

## Bare-metal finale

The [llm.asm Phase 2 example](https://github.com/alesha-pro/llm.asm/blob/main/02-baremetal-os/README.md) boots a dedicated inference system with its own runtime support. On a compatible rehearsed host, build it and use the documented QEMU/KVM path. A QEMU run is a virtualized/emulated demonstration, not a measurement on physical bare metal.

```bash
make os FAST_Q8=1
make os-run MODEL=models/qwen3-0.6b-q8_0.asmbin SMP=2
```

Show the separate weights file, boot, request, and actual output. Ask which component now performs startup, memory setup, device I/O, and CPU coordination. Removing a general-purpose OS moves responsibilities; it does not remove their necessity.

Distinguish **it boots**, **it generates**, and **its result meets a requirement**. Each statement requires different evidence. Use a prepared x86-64 host or labeled recording; an Apple Silicon laptop is not a native execution target for this x86-64 binary. Do not make students install a hypervisor to finish the lab.

## Advanced kernel case studies

**Advanced (optional):** a short research discussion, never a required installation or a production deployment recipe.

Folder 04, [Ring -1 kernel surgeon](https://github.com/alesha-pro/llm.asm/tree/main/04-ring1-kernel-surgeon), describes a hypervisor-based diagnostic/patch system using a separate model and validation pipeline. This later implementation includes freestanding C as well as assembly.

Ask: if a patch skips a faulting operation and the kernel continues, what establishes that the intended computation is correct? Check return values, data invariants, canaries, locks, repeat calls, and application behavior. Uptime alone is weak evidence. A patch-shape validator and a semantic postcondition verifier check different properties; stopping or delegating can be the right outcome.

Folder 05, [eBPF-Jev](https://github.com/alesha-pro/llm.asm/tree/main/05-ebpf-jev), describes a small INT8 recurrent decision model at Linux security hooks. It is not a conversational Transformer. [LSM BPF](https://docs.kernel.org/bpf/prog_lsm.html) provides an enforcement attachment point; [eBPF verification](https://docs.kernel.org/bpf/verifier.html) checks program constraints, not the accuracy of a learned security policy.

Ask students to design separate checks for false denies, missed harmful actions, state across process chains, and latency. For a verification gym, define observations, bounded actions, reset behavior, and independent postconditions. Split structurally related task families carefully between training and evaluation. Treat upstream reported results as hypotheses to reproduce, with their scope and environment stated.

## Quick quiz

<details markdown="1">
<summary>Q1. A model returns a tool name. Which part executes it?</summary>

The application's agent/tool implementation validates and authorizes the proposal, invokes the operation, and returns the actual observation. Predicting a function name does not itself execute that function.

</details>

<details markdown="1">
<summary>Q2. Why can a game action be cheaper than an open-ended reply?</summary>

A particular controller can use a short observation, a small allowed action set, and reused state. That does not establish the same latency for arbitrary chat, raw-pixel perception, or another model/device.

</details>

<details markdown="1">
<summary>Q3. What changes during training, and what may change during inference?</summary>

Training updates parameters using an objective and update rule. Inference can change token history, caches, recurrent state, and sampled outputs while preserving the saved weights.

</details>

<details markdown="1">
<summary>Q4. The agent reports a green test run. What do you accept?</summary>

Inspect the patch and independently execute the intended tests against the submitted implementation. Retain the observation and state its scope. A model statement, a zero exit status, and semantic correctness are different claims.

</details>

<details markdown="1">
<summary>Q5. Does this class change the required Pydantic AI service?</summary>

No. Framework and runtime comparisons are optional study. The existing required stack, HTTP service boundary, backend-owned persistence, checkpoints, deadlines, and open-source rules remain authoritative in the course guide.

</details>

## Instructor preparation and fallbacks

Pin repository/package versions, record model identifiers and settings, preload downloads, and rehearse the actual browser/device. Keep every result labeled live, recorded, source-only, or unmeasured. The source-based upstream runbooks here are not claims of a successful course reproduction.

| Blocker | Teaching fallback |
|---|---|
| No browser model or insufficient memory | Work through the screenshot trace and use the offline Python lab |
| No x86-64 host | Inspect native source and sizes; use browser inference or a labeled recording |
| Assembly training unavailable | Train the included bigram example; state its simpler architecture |
| unkernel boot unavailable | Trace the command/result contract and mark execution unobserved |
| lo0 lacks workspace integration | Use an available approved coding tool or explicit manual walkthrough |
| Bare-metal/KVM unavailable | Use a labeled recording or explain the runtime responsibilities |

For quantitative comparisons, fix the task and relevant configuration; record machine/browser, warm/cold state, prefix/output lengths, sampling, tools, attempts, failures, and actual timings. Include a simple deterministic baseline. Do not turn an unavailable measurement into a reconstructed number.

Maintainers run `python3 .github/scripts/check_weights_lab.py`. It checks the intentional baseline failure, reference cases, tiny training/sampling invariance, and policy fixture without models, network, or native assembly. CI also builds the rendered page and course PDF. These checks do not reproduce upstream systems or measure real-model quality.

## Sources

Primary technical sources reviewed 29 November 2026:

- [llm.asm repository](https://github.com/alesha-pro/llm.asm), including its [inference](https://github.com/alesha-pro/llm.asm/blob/main/01-qwen3-inference/README.md), [bootable runtime](https://github.com/alesha-pro/llm.asm/blob/main/02-baremetal-os/README.md), and [separate trainer](https://github.com/alesha-pro/llm.asm/blob/main/03-minigpt-train/README.md).
- [Tesseracted LLM.OS explanation](https://tesseracted.com/experiments-llm-os/): browser application, Python route, game observations, and specialized inference strategy.
- [unkernel documentation](https://github.com/pithings/unkernel): kernel, guest ISA, runtime services, and configured host capabilities.
- [libfx overview](https://fx.sh/docs/lib), [tools](https://fx.sh/docs/lib/tools), and [durability](https://fx.sh/docs/lib/durability).
- [Qwen3.5-0.8B model card](https://huggingface.co/Qwen/Qwen3.5-0.8B) and [Unsloth's GGUF package](https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF).
- [WebAssembly's security model](https://webassembly.org/docs/security/), [Linux LSM BPF](https://docs.kernel.org/bpf/prog_lsm.html), and [the eBPF verifier](https://docs.kernel.org/bpf/verifier.html).

The screenshot trace is a supplied single observation, not a course benchmark. The game is Cosmic Inw4ders by Pierro, distributed by its author under CC BY-NC-SA 4.0; this page draws its own explanatory diagram and does not redistribute the game or screenshot. The Python exercises and controller fixture are original teaching material. All repository reference answers are public.

[Course home](../README.md) · [Local inference](local-inference.md) · [Agent sandboxes](agent-sandboxes.md)

<!-- {% endraw %} -->
