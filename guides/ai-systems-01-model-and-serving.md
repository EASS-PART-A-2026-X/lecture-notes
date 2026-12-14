# Part 1 · Building and serving models: the big picture

<!-- {% raw %} -->

[Course home](../README.md) · [Optional depth](optional-depth.md) · [Capacity lab](#lab-find-the-bottleneck-and-check-multi-hop-drift)

*Optional · not graded* — **What caps the number of recipes saved per minute?**

<figure class="lesson-trace">
  <figcaption>One Recipe Box save</figcaption>
  <ol>
    <li>A user clicks Save.</li>
    <li>The frontend sends a request.</li>
    <li>The backend saves the recipe.</li>
  </ol>
</figure>

At 40 clicks per minute, the backend is at capacity: 15 saves per minute.

**Predict first:** Double only the clicks to 80 per minute. How many more recipes can the backend save?

<details markdown="1">
<summary>Check your prediction</summary>

None. Every save goes through the same backend, so the limit stays at 15 per minute. Count completed saves, not clicks.

The slowest stage also caps useful work in the lab: `goodput <= min(inference, sandboxes, graders, learner)`. If sandboxes are full, extra inference GPUs can sit idle.

</details>

> **Optional; not graded:** This three-part mini-series sits **outside** the EASS Class X syllabus. It adds zero deadlines, assignments, GPUs, or paid accounts. Finish your [Recipe Box milestones](learning-map.md) first, then read these three sessions as a simple map of how real-world AI systems work from end to end.

<details markdown="1" class="lecture-toc">
<summary>On this page</summary>

- [The knowledge graph: five connected parts](#the-knowledge-graph-five-connected-parts)
- [How Recipe Box maps to a frontier AI system](#how-recipe-box-maps-to-a-frontier-ai-system)
- [All 13 lifecycle stages in four simple phases](#all-13-lifecycle-stages-in-four-simple-phases)
- [Explore how the field progressed](#explore-how-the-field-progressed)
- [How the 16-layer stack fits underneath](#how-the-16-layer-stack-fits-underneath)
- [Deep dive: building vs. serving a model](#deep-dive-building-vs-serving-a-model)
- [NVIDIA examples: from weights to running agents](#nvidia-examples-from-weights-to-running-agents)
- [Sharing reading work across different models](#sharing-reading-work-across-different-models)
- [Lab: find the bottleneck and check multi-hop drift](#lab-find-the-bottleneck-and-check-multi-hop-drift)
- [Quick quiz](#quick-quiz)
- [Sources](#sources)

</details>

<nav class="aisys-hero" aria-label="AI Systems 3-part series">
  <div class="aisys-hero-eyebrow">
    <span class="aisys-pill aisys-pill--navy">Beyond EASS · Optional Track</span>
    <span class="aisys-hero-meta">5 Diagrams · 2 Live Simulators · Zero GPUs</span>
  </div>
  <ol class="aisys-hero-steps">
    <li class="aisys-hero-step is-active" aria-current="page"><span class="aisys-step-num">1</span><span class="aisys-step-text"><strong>Build &amp; Serve</strong><small>Data, Weights, MoE &amp; KV</small></span></li>
    <li class="aisys-hero-step"><a href="ai-systems-02-rl-and-rollouts.html"><span class="aisys-step-num">2</span><span class="aisys-step-text"><strong>RL &amp; Rollouts</strong><small>GRPO, Lag &amp; Parity</small></span></a></li>
    <li class="aisys-hero-step"><a href="ai-systems-03-environments-state-roadmap.html"><span class="aisys-step-num">3</span><span class="aisys-step-text"><strong>Sandboxes &amp; State</strong><small>CoW, Rewind &amp; Finish</small></span></a></li>
  </ol>
</nav>

**You will be able to:** trace the five-node knowledge graph that connects data, weights, serving, sandboxes, and grading; explain all 13 lifecycle stages without jargon; compute a tiny toy training budget by hand; explain with tiny numbers how DeepSeek and Kimi cut compute (MoE), memory (MLA, sparse and linear attention), and training risk (MuonClip); spot why adding GPUs fails when sandboxes are slow; and see how *Plato's Key* and *Speculative Encoding* let different models share reading work.

<details markdown="1">
<summary>Terms used on this page (plain English)</summary>

- **Weights:** the millions or billions of saved numbers inside a trained model—like its permanent recipe book.
- **Token:** one chunk of text (roughly three-quarters of an English word) that a model reads or writes.
- **Goodput:** useful, verified work finished per minute—counting real progress, not wasted retries or crashed runs.
- **Prefill and decode:** *prefill* is reading your prompt once to prepare a scratchpad; *decode* is writing the reply one token at a time.
- **KV cache (scratchpad):** temporary attention notes a model builds while reading a prompt so it does not re-read the whole prompt on every output word.
- **Hidden state:** the internal list of numbers representing what the model "understands" at a given token.
- **Inference:** running an already-trained model to get an answer (weights stay frozen).
- **MoE (Mixture of Experts):** a model split into specialist sub-networks so each token wakes up only a small fraction of the weights.
- **Sharding (`FSDP` / `ZeRO`):** splitting a giant model's weights and training memory across multiple GPUs so it fits without crashing (*Fully Sharded Data Parallel* / *Zero Redundancy Optimizer*).
- **Fast links &amp; collectives (`NVLink`, `RDMA`, `NCCL`):** ultra-fast cables connecting GPUs inside one server (`NVLink`) or across servers (`RDMA`), plus the software library (`NCCL`) that coordinates data transfers between them.
- **Quantization (`FP8`, `FP4`) &amp; GPU kernels (`CUTLASS`, `Triton`):** shrinking each number from 16 bits down to 8-bit (`FP8`) or 4-bit (`FP4`) floating point to save memory and bandwidth, and writing fast low-level GPU math routines (`CUTLASS` C++ templates or the `Triton` Python-like GPU compiler).
- **`SFT` and `DPO`:** *Supervised Fine-Tuning (`SFT`)* teaches a model by copying expert examples; *Direct Preference Optimization (`DPO`)* teaches it by comparing a better answer against a worse answer.
- **Linux `cgroups`:** built-in Linux kernel resource limits that cap how much CPU and RAM a single container can use.
- **Procrustes rotation:** turning and scaling one coordinate map until its directions line up with another map—like rotating a tourist map until North points straight up.
- **`MLA` (Multi-head Latent Attention):** DeepSeek's KV-compression trick that squeezes all attention keys and values into one tiny shared vector `c_KV` per token instead of storing full-size per-head notes.
- **Sparse attention (`NSA` / `DSA`):** reading only the most relevant parts of a long prompt—selected blocks plus summaries and a local window (`NSA`), or the top-`k` past tokens picked by a tiny "lightning indexer" (`DSA`, `k = 2,048` in DeepSeek-V3.2)—instead of every token.
- **Linear attention (`KDA` / `Kimi Linear`):** replacing a growing per-token KV list with one fixed-size memory matrix `S_t` updated every token; Kimi Linear mixes `3` such layers with `1` full-attention layer, cutting KV memory by up to `75%`.
- **Conditional memory (`Engram`):** DeepSeek's `O(1)` static fact lookup table (offloaded to cheap host CPU RAM) so expensive GPU MoE experts spend compute on reasoning instead of memorizing trivia.
- **`MuonClip` (`QK-Clip`):** Moonshot AI's optimizer for Kimi K2 that rescales runaway attention matrices (`W_Q`, `W_K`) so trillion-parameter training never suffers loss spikes.
- **DeepSeek open stack (`FlashMLA`, `DeepEP`, `DeepGEMM`, `3FS`, `DualPipe`):** open-source Hopper `MLA` decode kernels (`FlashMLA`), `MoE` `NVLink`/`RDMA` all-to-all dispatch (`DeepEP`), fine-grained 8-bit `FP8` matrix math (`DeepGEMM`), fast `RDMA` distributed storage (`3FS`), and bidirectional pipeline scheduling (`DualPipe`) that hides idle GPU bubbles.
- **Forward pass, backward pass, &amp; gradient:** in training, the *forward pass* predicts the next token, the *backward pass* calculates how wrong each weight was, and the *gradient* is the nudge telling each weight which way to move.
- **Logit / logits:** raw unnormalized scores a model outputs for every candidate token (or attention pair) before converting them into probabilities.
- **Checkpoint &amp; mixed precision:** a *checkpoint* saves model weights, optimizer state, and exact data-loader position so crashed runs resume cleanly; *mixed precision* runs fast math in 8/16-bit while storing master weights in higher precision.
- **Loss masking, curricula, distillation, &amp; on-policy:** *loss masking* grades only the assistant's own replies (not pasted user/tool text); *curricula* order training data from simpler to harder topics; *distillation* teaches a small student model from a larger teacher—*on-policy* means grading the student's *own* live answers.
- **Prefix caching, continuous batching, disaggregation, &amp; roofline:** *prefix caching* reuses KV notes for identical prompt starts; *continuous batching* inserts waiting requests as soon as any reply finishes; *disaggregation* runs prefill and decode on separate GPU pools; and the *roofline* (`P <= min(P_peak, B_memory × I)`) caps serving speed by either raw math speed or memory bytes per second.
- **Speculative decoding &amp; draft model:** speeding up single-model *writing* by letting a tiny fast *draft model* propose several tokens and verifying them in one exact pass of the main model (different from *Speculative Encoding*, which translates KV across models).
- **Context &amp; expert parallelism:** splitting very long prompts across GPUs (*context parallelism*) and placing different `MoE` experts on different GPUs (*expert parallelism*).
- **Orthogonal (`R^T · R = I`), recurrent / delta rule, &amp; Chinchilla:** an *orthogonal* matrix rotates vectors without stretching or skewing them; a *recurrent* layer updates one fixed state per token using the *delta rule* (erase conflicts, then write new values); *Chinchilla* (`D ≈ 20 · N`) is the classic compute-optimal ratio of training tokens to weights.
- **Sandboxes (`Firecracker` / `gVisor`) &amp; tenants:** isolated microVMs/user-space kernels that run untrusted code safely, keeping separate customers (*tenants*) strictly isolated.
- **Powers &amp; scientific notation (`10^6`, `0.969^6`):** writing `10^6` just means multiplying `10` six times (`1,000,000`), and `0.969^6` means multiplying `0.969` six times (`≈ 0.828`, or `82.8%`).
- **Big-O growth (`O(1)`, `O(T)`, `O(T^2)`):** how fast cost grows as prompt length `T` grows—`O(1)` stays flat (instant lookup), `O(T)` doubles when text doubles (like `KV` size), and `O(T^2)` jumps `4×` when text doubles (comparing every token to every earlier token).
- **Scalar, vector, matrix, transpose (`ᵀ`), &amp; identity (`I`):** a *scalar* is one plain number (like `0.9`); a *vector* is one short list of numbers (like one token's notes); a *matrix* is a rectangular grid of numbers; adding `ᵀ` flips a horizontal list vertical so lengths multiply cleanly into scores; and `I` is the "do-nothing" diagonal identity matrix (`1`s on the diagonal, `0`s elsewhere).
- **Frobenius norm (`||A − B||_F`) &amp; closed-form:** `||A − B||_F` simply measures the total squared error gap between grid `A` and grid `B` (like plain root-mean-square error summed over every cell); *closed-form* means one direct algebra formula finds the best rotation in a single calculation without running a training loop.
- **Key (`K`), Value (`V`), &amp; kernel fusion:** each past token leaves a *Key* label ("what topic am I about?") and a *Value* summary ("what details I hold") inside the `KV` cache; *kernel fusion* packs several tiny GPU math steps into one faster GPU routine so memory is read once instead of three times.

</details>

## The knowledge graph: five connected parts

Modern AI infrastructure has evolved through three waves: first systems that **learn** intelligence (distributed training), second systems that **serve** intelligence quickly (distributed inference), and now systems that **experiment and verify** on their own (autonomous execution).

<aside class="aisys-story" aria-label="Running 64k pytest case study" markdown="1">
<div class="aisys-story-head"><span class="aisys-pill aisys-pill--teal">Running Case Study · Part 1 of 3</span></div>

**One running story across all three parts:** Imagine building an AI coding agent to **fix a failing `pytest` bug inside a `64,000`-token Python repository**. In **Part 1**, we build the model's weights, serve `64,000`-token prompts quickly without blowing GPU memory, and share reading work between two models. In **Part 2**, the agent practices `4` candidate patches in parallel and learns from real `pytest` outcomes. In **Part 3**, we lock down the sandbox, respect the Rewind Wall, verify fairly, and log exact training receipts.

</aside>

Instead of memorizing forty buzzwords, picture one **five-node loop** controlled by an orchestrator (`Control Plane`):

1. **Clean Data** trains **Model Weights**.
2. **Model Weights** load into **Fast Serving** so the model can read and propose actions.
3. **Fast Serving** sends code or tool calls into a **Sandbox** to try them safely.
4. A **Trusted Grader** checks whether the sandbox work actually passed hidden tests.
5. Passing traces and rewards flow back to improve **Clean Data** and **Model Weights**.

Every engineering goal across all three sessions aims at one metric: **maximum useful, verified work per dollar, per second, and per unit of energy**.

<figure class="course-diagram course-diagram--wide">
  <div class="diagram-scroll" role="region" tabindex="0" aria-label="AI systems knowledge graph diagram, scroll horizontally">
    <img src="../assets/diagrams/aisys-lifecycle-and-stack.svg" alt="Control plane over a five-node loop: Clean Data to Weights to Serving to Sandbox to Trusted Grader and back, over shared GPUs, links, Linux isolation, and storage." width="960" height="500">
  </div>
  <figcaption><strong>One connected knowledge graph.</strong> Every box depends on the box before it; the Control Plane passes small job IDs and rules, never huge model weight files. <span class="screen-only">On a narrow screen, scroll sideways.</span> <a href="../assets/diagrams/aisys-lifecycle-and-stack.svg">Open the diagram at full size</a>.</figcaption>
</figure>

<details markdown="1">
<summary>Text version of the diagram</summary>

The Control Plane coordinates five connected nodes over a shared base (GPUs, fast network links, Linux isolation, and storage for checkpoints and KV scratchpads): `1. Clean Data` trains `2. Weights`, which load into `3. Serving`, which runs tool calls in `4. Sandbox`, which is checked by `5. Trusted Grader`, which feeds rewards and new traces back to Data and Weights.

</details>

## How Recipe Box maps to a frontier AI system

You already built the small-scale version of this graph in EASS:

| Everyday Recipe Box idea | Frontier AI systems equivalent | Why the edge exists |
|---|---|---|
| Your SQLite database + seed data | **Clean Data &amp; Shards** (Stage 1) | Bad or duplicate input teaches bad habits |
| `AI_MODEL` in `.env` | **Model Weights** (Stages 2–7) | Saved knowledge; frozen while serving users |
| `ai-service` calling Ollama | **Fast Serving** (Stages 9–10) | Turns prompts + scratchpad into tokens fast |
| `sandbox_probe.py` container | **Sandbox Execution** (Stage 11) | Runs untrusted generated code safely |
| FastAPI Pydantic check + `pytest` | **Trusted Grader** (Stage 8) | Never trust the model's claim of "done" |
| Docker Compose + CI | **Control Plane** (`L11` Orchestrator) | Starts, stops, budgets, and records versions |

## All 13 lifecycle stages in four simple phases

Real AI labs do not run these 13 stages strictly one-by-one; they run them in parallel loops. Notice that every stage follows the same story: **what it does → why it broke → how engineers fixed it → where it stands today**.

### Phase A · Build the model (Stages 0–4 and 7)

| Stage | Simple core steps | Key innovation &amp; main problem | How it was addressed &amp; status |
|---|---|---|---|
| **0. Infrastructure** | Wire GPUs, CPUs, fast links, and disks | Topology-aware clusters; **problem:** idle GPUs waiting on slow network | Managed via Ray, Slurm, Kubernetes + NVLink/RDMA (**Mature core**) |
| **1. Data engineering** | Crawl, clean, remove duplicates, filter privacy, convert to token files | Content-hashed manifests (DataTrove, Dolma); **problem:** crashed runs lose track of which rows were read | Checkpointable data loaders save exact file + row cursor (**Standard; synthetic curation active**) |
| **2. Pretraining** | Predict the next token on billions of examples | Splitting one giant model across many GPUs (6D parallelism — splitting data, layers, and matrices across GPUs + mixed precision); **problem:** out-of-memory crashes &amp; silent math errors | Shard parameters/optimizer state (FSDP/ZeRO) + periodic parity checks (**Mature dense; MoE active**) |
| **3. Mid-training** | Continue training on math, code, long docs, and tool formats | Context parallelism for huge inputs; **problem:** forgetting earlier skills | Mix replay data with domain curricula (**Standard practice**) |
| **4. SFT (Supervised Fine-Tuning / imitation)** | Show input → expert tool call → expert answer examples | Loss masking so gradients only score assistant turns, not user/tool text; **problem:** model only imitates | Pair SFT with Reinforcement Learning (RL) exploration in Part 2 (**Standard: TRL, TorchTune, TorchTitan**) |
| **7. Distillation** | Teach a small fast model from a large smart teacher | *On-policy* distillation grades the student's own answers; **problem:** student drifts on multi-step tasks | Teacher grades student rollouts rather than static essays (**Widely used for efficiency**) |

### Phase B · Serve it fast (Stages 9–10)

| Stage | Simple core steps | Key innovation &amp; main problem | How it was addressed &amp; status |
|---|---|---|---|
| **9. Deployment opt.** | Shrink weight precision (16-bit → 8/4-bit) &amp; compile GPU kernels | Kernel fusion &amp; quantization; **problem:** shrinking numbers can break accuracy | Re-run held-out quality tests on every quantized build (**Mature; 4-bit FP4 active**) |
| **10. Inference** | Read prompt once (prefill), then emit 1 token per step (decode) | Paged KV memory (vLLM), continuous batching (Orca), prefix reuse (SGLang); **problem:** KV scratchpad fills GPU memory | Virtualized KV blocks + optional prefill/decode splitting (**Mature single-model; cross-model new**) |

### Phase C &amp; D · Practice, grade, and improve (Stages 5, 6, 8, 11, 12 — covered in Parts 2 &amp; 3)

- **Stage 5 (Direct Preference Optimization, DPO)** &amp; **Stage 6 (Reinforcement Learning, RL &amp; rollouts):** model tries problems itself and learns from graded rewards (**Part 2**).
- **Stage 11 (Agentic execution)** &amp; **Stage 8 (Evaluation)** &amp; **Stage 12 (Feedback):** sandboxes run untrusted code safely, hidden graders separate broken sandboxes from wrong answers, and verified traces feed future training (**Part 3**).

## Explore how the field progressed

Pick any of the six core themes below and step from the **early problem**, through the **breakthrough**, to **today's open gaps**.

<div class="sim aisys-sim" id="sim-aisys-progress" role="group" aria-label="How AI systems progressed explorer" markdown="1">

<p class="sim-title"><strong>Interactive explorer: concepts, problems, and field progress</strong></p>

<div class="sim-fallback" markdown="1">

**Worked example without JavaScript:** On **Cross-model context**, prefix caching breaks whenever two agents use different model families, forcing Model B to re-read all 64k raw tokens (`1. Early problem`). **Plato's Key** solved the geometry question using a zero-training Procrustes rotation + scale (`2. Breakthrough`: `~99%` relative chaining), and **Speculative Encoding** pushed serving speed with a 2.35B MoE translator (`3. Today's status`: reported `96.9%` retention and up to `7.5×` prefill speedup, while leaving multi-hop drift and tenant isolation as open engineering checks).

</div>
</div>

## How the 16-layer stack fits underneath

Engineers split the stack into layers (`L0`–`L15`) so you can upgrade one layer (like swapping vLLM for SGLang) without rewriting everything else:

- **`L0`–`L3` (Machines &amp; OS):** GPUs/CPUs, fast links (NVLink, RDMA), Linux containers/sandboxes (`cgroups`), and cluster schedulers (Ray, Kubernetes, Slurm).
- **`L4`–`L7` (Speed &amp; Storage):** fast GPU math kernels (FlashAttention, CUTLASS), compilers (Triton), multi-GPU communication (NCCL, FSDP), and storage for datasets, checkpoints, and KV caches (S3, Mooncake, LMCache).
- **`L8`–`L10` (Three Runtimes):** Training (TorchTitan, Megatron-LM), Inference (vLLM, SGLang, Dynamo), and Sandboxes (Firecracker, gVisor).
- **`L11`–`L15` (Brains &amp; Grading):** Orchestrators (Ray, Monarch), RL engines (verl, AReaL, Prime-RL, slime), Environments (Harbor, OpenEnv), Graders (Inspect AI), and user apps.

## Deep dive: building vs. serving a model

For a single request on your own machine, see [Local inference](local-inference.md).

### Worked-by-hand: how much math does pretraining do?
For a standard dense model, total training math operations follow a simple rule of thumb: `C ≈ 6 · N · D` (`N` = number of weights, `D` = number of training tokens; forward pass is `~2ND`, backward pass is `~4ND`).

Try a tiny toy example on paper: `N = 1,000,000` weights (`10^6`) trained on `D = 10,000,000` tokens (`10^7`).
- `C ≈ 6 × 10^6 × 10^7 = 6 × 10^13` operations.
- Now scale `N` to `70B` and `D` to `15T`—that is why pretraining needs thousands of GPUs, **checkpointable data loaders** (saving both weights *and* exact dataset position so a crash never re-trains on the same rows), and corruption detectors for faulty GPUs.

<div class="aisys-eq" markdown="1">
<div class="aisys-eq-top">
  <span class="aisys-pill aisys-pill--navy">Formula · Training Compute Budget</span>
  <code class="aisys-eq-formula">C ≈ 6 × N_active × D  (dense: N_active = N; Chinchilla: D ≈ 20 × N)</code>
</div>
<p class="aisys-eq-plain" markdown="1"><strong>Read it out loud:</strong> Total pretraining math is <code>6</code> times the weights actually woken up per token (<code>N_active</code>) times the total training tokens (<code>D</code>).</p>
<div class="aisys-eq-grid" markdown="1">
<div class="aisys-eq-box" markdown="1">

**What every symbol means**

- `C`: total multiply-and-add operations across the whole training run.
- `6`: roughly `2×` operations in the **forward pass** (guess the next token) + `4×` operations in the **backward pass** (compute error + weight nudges).
- `N` &amp; `N_active`: total stored weights vs. weights used per token (`N_active = N` for dense models; much smaller for `MoE`).
- `D`: total training tokens (`D ≈ 20 × N` is Chinchilla's compute-only optimum).

</div>
<div class="aisys-eq-box aisys-eq-box--example" markdown="1">

**Tiny number plug-in**

- **Toy dense model:** `N = 10^6` weights on `D = 10^7` tokens → `6 × 10^6 × 10^7 = 6 × 10^13` ops.
- **Chinchilla vs. serving:** for `70B` weights, `D ≈ 20 × 70B = 1.4T` tokens—labs train to `15T+` so a smaller model is cheaper to serve.
- **MoE savings (DeepSeek-V3):** `671B` total weights with `N_active = 37B` on `14.8T` tokens → `≈ 3.3 × 10^24` ops instead of `≈ 6.0 × 10^25` (`18×` savings!).

</div>
</div>
</div>

### Worked-by-hand: why serving slows down as conversations grow
When serving a user, [Visual inference engineering](inference-engineering.md) shows that **prefill** is compute-limited while **decode** is limited by how fast bytes move out of GPU memory: `P <= min(P_peak, B_memory × I)` (where `P_peak` is the GPU's peak math speed, `B_memory` is memory bandwidth in bytes/second, and `I` is math operations done per byte loaded). Each user also keeps a KV scratchpad of size `M_KV = 2 · L · T · H_KV · d_h · s` (the `2` is for storing both *key* and *value* notes, `L` is the number of model layers, `T` is the number of tokens in the conversation, `H_KV` is the number of attention heads, `d_h` is the size of each head, and `s` is bytes per number). Double `T` from `1,000` to `2,000` tokens, and `M_KV` immediately doubles!

<div class="aisys-eq" markdown="1">
<div class="aisys-eq-top">
  <span class="aisys-pill aisys-pill--navy">Formula · Serving Roofline &amp; KV Scratchpad</span>
  <code class="aisys-eq-formula">P ≤ min(P_peak, B_memory × I)   ·   M_KV = 2 × L × T × H_KV × d_h × s</code>
</div>
<p class="aisys-eq-plain" markdown="1"><strong>Read it out loud:</strong> Serving speed (<code>P</code>) hits whichever ceiling is lower—your GPU chef's chopping speed or the slow grocery cart bringing bytes from RAM—while your <code>KV</code> scratchpad grows linearly with prompt length <code>T</code>.</p>
<div class="aisys-eq-grid" markdown="1">
<div class="aisys-eq-box" markdown="1">

**What every symbol means**

- `P_peak` &amp; `B_memory`: the **kitchen chef's** top math speed vs. the **slow grocery cart's** memory bandwidth (bytes/sec).
- `I`: math ops done per byte fetched—high in **prefill** (many tokens together), tiny in **decode** (one token per step).
- `2 × L × T × H_KV × d_h × s`: `2` (Key + Value) × layers (`L`) × tokens (`T`) × KV heads (`H_KV`) × head size (`d_h`) × bytes (`s`).

</div>
<div class="aisys-eq-box aisys-eq-box--example" markdown="1">

**Tiny number plug-in**

- **Roofline wall:** with `P_peak = 100` ops/s, `B_memory = 10` bytes/s, and `I = 2` ops/byte → `min(100, 10 × 2) = 20` ops/s (cart-bound!).
- **Tiny KV cache:** `2 × 2 layers × 10 tokens × 4 heads × 64 dims × 2 bytes = 20,480 bytes ≈ 20 KB`.
- **Double the chat:** grow `T` from `10` to `20` tokens → `M_KV` doubles to `40,960 bytes ≈ 40 KB`.

</div>
</div>
</div>

> **Simpler is enough:** Keep prefill and decode on the same GPU workers when starting out. Only split them onto separate pools (disaggregation) when profiling proves long prompts are stalling live user typing enough to justify copying KV caches over the network.

<figure class="course-diagram course-diagram--wide">
  <div class="diagram-scroll" role="region" tabindex="0" aria-label="How training builds weights versus why serving hits the Roofline wall diagram, scroll horizontally">
    <img src="../assets/diagrams/aisys-training-and-roofline.svg" alt="Left panel diagrams the 4-step training cycle totaling roughly 6 N D ops and compares Chinchilla 1.4T token training against 15T+ serving-optimized training. Right panel plots the Serving Roofline separating memory-bound decode from compute-bound prefill, plus contiguous wasted KV memory versus packed PagedAttention blocks." width="960" height="460">
  </div>
  <figcaption><strong>Building weights vs. serving them fast.</strong> Training loops through forward and backward passes (<code>6 · N · D</code>); serving splits into compute-bound prefill, memory-bound decode, and paged KV blocks. <span class="screen-only">On a narrow screen, scroll sideways.</span> <a href="../assets/diagrams/aisys-training-and-roofline.svg">Open the diagram at full size</a>.</figcaption>
</figure>

<details markdown="1">
<summary>Text version of the diagram</summary>

Left (`1. One training step`): predicts next token scores (`~2·N·D`), checks loss against truth, computes weight gradients (`~4·N·D`), and steps the optimizer with checkpoints (`C ≈ 6·N·D` total). Below it, Chinchilla's `D ≈ 20·N` (`1.4T` tokens for `70B`) optimizes training compute alone, whereas over-training (`15T+` tokens) yields a smaller model that is cheaper to serve. Right (`2. Serving Roofline & Paged KV`): speed hits a slanted memory bandwidth ceiling (`B_memory × I`) during 1-token-at-a-time decode and hits peak compute (`P_peak`) during prefill; `PagedAttention` packs KV blocks without wasted gaps so larger batches fit in GPU RAM.

</details>

### Worked-by-hand: how DeepSeek and Kimi beat the compute, memory, and stability walls

Eight short ideas explain how 2025–2026 open models keep our `64,000`-token repo affordable. Every number below is either toy arithmetic or an author-reported figure.

1. **MoE: pay only for the experts you use.** Training compute counts *active* weights: `C ≈ 6 · N_active · D`. DeepSeek-V3 (`671B` total, `37B` active, `14.8T` tokens): `6 × 37×10^9 × 14.8×10^12 ≈ 3.3 × 10^24` operations. Kimi K2 (`1T` total, `32B` active, `15.5T` tokens): `≈ 3.0 × 10^24`. A dense `671B` model on the same data would need `≈ 6.0 × 10^25`—about `18×` more. (Rule of thumb only: it ignores attention math and routing overhead, and all `671B` weights must still be stored.) Side note: Chinchilla's compute-optimal rule is `D ≈ 20 · N` (a `70B` model → `1.4T` tokens); today's models train on far more tokens because a smaller, longer-trained model is cheaper to serve.
2. **The attention wall (`O(T^2)`).** In causal attention, token `t` compares itself with all `t` tokens so far: `T · (T + 1) / 2` pairs per layer per head. At `T = 64,000` that is `≈ 2.05 billion` pairs, while the KV cache `M_KV` grows linearly with `T`.
3. **DeepSeek `MLA`: compress the KV cache.** Plain multi-head attention stores a key and a value for every head: `2 · H · d_h` numbers per token per layer. `MLA` stores one compressed latent `c_KV` of width `d_c` plus a small position key of width `d_R`: `d_c + d_R` numbers. With DeepSeek-V3's settings (`H = 128`, `d_h = 128`, `d_c = 512`, `d_R = 64`): `32,768` vs `576` numbers—about `57×` smaller than plain multi-head attention with the same heads.
4. **Sparse attention: read only what matters.** [Native Sparse Attention (`NSA`)](https://arxiv.org/abs/2502.11089) (research, February 2025) mixes three cheap views of the past: compressed block summaries, a few selected full-detail blocks, and a sliding local window. [DeepSeek-V3.2](https://arxiv.org/abs/2512.02556)'s *DeepSeek Sparse Attention* (`DSA`) uses a tiny FP8 "lightning indexer" to score past tokens, then runs full attention on only the top `k = 2,048`. At `T = 64,000`, the last token reads `2,048 / 64,000 = 3.2%` of the prompt, and total core-attention pairs drop from `≈ 2.05 billion` to `≈ 0.13 billion` (`≈ 16×` fewer; the saving grows as prompts get longer). The indexer still glances at every past token, but with far cheaper math.

<div class="aisys-eq" markdown="1">
<div class="aisys-eq-top">
  <span class="aisys-pill aisys-pill--navy">Formula · Attention Pairs vs. Sparse Top-k &amp; MLA</span>
  <code class="aisys-eq-formula">Dense pairs = T × (T + 1) / 2   ·   MLA: 2 × H × d_h → d_c + d_R</code>
</div>
<p class="aisys-eq-plain" markdown="1"><strong>Read it out loud:</strong> Full attention compares every token to all earlier tokens (<code>O(T^2)</code> pairs), while <code>DSA</code> reads only the top <code>k</code> matches and <code>MLA</code> compresses each token's <code>KV</code> notes into one small shared summary.</p>
<div class="aisys-eq-grid" markdown="1">
<div class="aisys-eq-box" markdown="1">

**What every symbol means**

- `T × (T + 1) / 2`: total token-to-token pairs across `T` tokens (`1 + 2 + … + T`).
- `k`: past tokens kept per step by `DSA`'s cheap FP8 "lightning indexer" (`k = 2,048` in DeepSeek-V3.2).
- `2 × H × d_h`: plain per-token `KV` numbers (`2` for Key + Value × heads `H` × head width `d_h`).
- `d_c + d_R`: `MLA`'s shared compressed vector (`c_KV`) plus one small position key (`d_R`).

</div>
<div class="aisys-eq-box aisys-eq-box--example" markdown="1">

**Tiny number plug-in**

- **Tiny prompt (`T = 4`):** `1 + 2 + 3 + 4 = 10` pairs (`4 × 5 / 2`). Double `T` to `8` → `36` pairs (nearly `4×`!).
- **64k repo (`T = 64,000`):** dense hits `≈ 2.05B` pairs; `DSA` (`k = 2,048`) drops core pairs to `≈ 0.13B` (`≈ 16×` fewer).
- **MLA compression (DeepSeek-V3):** `2 × 128 × 128 = 32,768` numbers shrink to `512 + 64 = 576` numbers (`≈ 57×` smaller `KV`!).

</div>
</div>
</div>

5. **Kimi Linear (`KDA`): a fixed-size memory.** Instead of a KV list that grows with `T`, a [`KDA`](https://arxiv.org/abs/2510.26692) layer keeps one fixed-size matrix `S_t` and updates it every token with a gated *delta rule*: `S_t = (I − β_t · k_t · k_tᵀ) · Diag(α_t) · S_{t−1} + β_t · k_t · v_tᵀ`. Read it right to left: fade old memory channel by channel (`α_t`, each between `0` and `1`), erase whatever conflicts with the new key (`I − β_t · k_t · k_tᵀ`), then write the new key–value pair (`β_t · k_t · v_tᵀ`, where `β_t` is a step size). Kimi Linear interleaves `3` KDA layers with `1` full-attention `MLA` layer, so KV memory drops by up to `75%` (not to zero), with up to `6×` faster decoding at `1M` tokens reported.
{:start="5"}

<div class="aisys-eq" markdown="1">
<div class="aisys-eq-top">
  <span class="aisys-pill aisys-pill--navy">Formula · KDA Fixed-Size Memory Update</span>
  <code class="aisys-eq-formula">S_t = (I − β_t · k_t · k_tᵀ) · Diag(α_t) · S_{t−1} + β_t · k_t · v_tᵀ</code>
</div>
<p class="aisys-eq-plain" markdown="1"><strong>Read it out loud:</strong> On each new token, update one fixed-size whiteboard <code>S_t</code> in three right-to-left steps: (1) fade old notes, (2) erase conflicts with the new topic <code>k_t</code>, and (3) write the new note <code>v_t</code>.</p>
<div class="aisys-eq-grid" markdown="1">
<div class="aisys-eq-box" markdown="1">

**What every symbol means**

- `S_{t−1}` → `S_t`: the fixed-size memory grid before and after token `t` (never grows with prompt length `T`!).
- `Diag(α_t)`: channel-by-channel fade dial (`α_t` between `0` and `1` dims stale memories).
- `I − β_t · k_t · k_tᵀ`: selective eraser—removes the part of old memory pointing along key `k_t` (`I` = keep unchanged; `ᵀ` flips a list vertical so lengths multiply).
- `+ β_t · k_t · v_tᵀ`: writes step-size `β_t` of the new key–value pair (`k_t`, `v_t`).

</div>
<div class="aisys-eq-box aisys-eq-box--example" markdown="1">

**Tiny number plug-in (1-number whiteboard)**

- Start with `old memory = 10` (`S_{t−1}`), fade `α_t = 0.9`, write step `β_t = 0.5`, unit key `k_t = 1`, new note `v_t = 20`.
- **1. Fade:** `0.9 × 10 = 9.0`.
- **2. Conflict-erase (`50%`):** `(1 − 0.5 × 1 × 1) × 9.0 = 4.5`.
- **3. Write `50%` of new note `20`:** `4.5 + 0.5 × 1 × 20 = 4.5 + 10 = 14.5` → `S_t = 14.5`!

</div>
</div>
</div>

6. **DeepSeek `Engram`: look facts up instead of recomputing them.** [Engram](https://arxiv.org/abs/2601.07372) adds an `O(1)` hashed `N`-gram memory table that can live in cheap host CPU RAM, so GPU experts spend their compute on reasoning instead of memorized phrases.
{:start="6"}

<figure class="course-diagram course-diagram--wide">
  <div class="diagram-scroll" role="region" tabindex="0" aria-label="Four ways modern models beat O(T squared) attention and KV-memory walls diagram, scroll horizontally">
    <img src="../assets/diagrams/aisys-attention-memory-walls.svg" alt="Four panels compare dense O(T squared) attention with 32,768 KV numbers against DeepSeek MLA compressing to 576 numbers (57x smaller), NSA and DSA top-2,048 sparse attention (16x fewer pairs), and Kimi Linear KDA fixed-size matrix plus DeepSeek Engram CPU lookup." width="960" height="520">
  </div>
  <figcaption><strong>Shrinking attention compute and scratchpad bytes.</strong> Four architectural choices cut long-context cost from quadratic dense scans down to compressed latents, selected blocks, fixed matrices, or static table lookups. <span class="screen-only">On a narrow screen, scroll sideways.</span> <a href="../assets/diagrams/aisys-attention-memory-walls.svg">Open the diagram at full size</a>.</figcaption>
</figure>

<details markdown="1">
<summary>Text version of the diagram</summary>

Panel 1 shows Full Attention filling the entire lower-triangular `O(T^2)` grid (`≈ 2.05B` pairs at `64k` tokens) and storing `32,768` KV numbers per token per layer. Panel 2 shows DeepSeek `MLA` compressing raw keys and values down to `576` latent numbers (`c_KV = 512` + `k_R = 64`), roughly `57×` smaller. Panel 3 shows `NSA` and DeepSeek-V3.2 `DSA` using an FP8 indexer to keep only the top `2,048` relevant tokens (`≈ 0.13B` pairs, `≈ 16×` fewer at `64k`). Panel 4 shows Kimi Linear (`KDA`) maintaining a constant-size recurrent state `S_t` in a `3:1` KDA:MLA hybrid (up to `75%` less KV, up to `6×` decode at `1M` reported) alongside DeepSeek `Engram` offloading static `N`-gram lookups to host CPU RAM.

</details>

7. **Kimi K2 `MuonClip`: stop training blow-ups.** Attention scores (logits) can explode and spike the loss. After each step, `QK-Clip` checks every head's largest score `S_max`. If it exceeds `τ = 100`, it computes `γ = τ / S_max` and multiplies that head's query and key weights (`W_Q`, `W_K`) by `√γ`, so their product shrinks by exactly `γ`. Toy example: `S_max = 400` → `γ = 0.25` → both weights × `0.5` → the score returns to `100`. [Kimi K2](https://arxiv.org/abs/2507.20534) reports training `1T` weights on `15.5T` tokens with zero loss spikes.
{:start="7"}

<div class="aisys-eq" markdown="1">
<div class="aisys-eq-top">
  <span class="aisys-pill aisys-pill--navy">Formula · MuonClip (QK-Clip) Stability</span>
  <code class="aisys-eq-formula">γ = τ / S_max   →   W_Q ← √γ · W_Q ,  W_K ← √γ · W_K</code>
</div>
<p class="aisys-eq-plain" markdown="1"><strong>Read it out loud:</strong> Whenever a head's top attention score (<code>S_max</code>) exceeds the safe ceiling (<code>τ</code>), scale both query weights (<code>W_Q</code>) and key weights (<code>W_K</code>) by the square root <code>√γ</code> so their product lands back at <code>τ</code>.</p>
<div class="aisys-eq-grid" markdown="1">
<div class="aisys-eq-box" markdown="1">

**What every symbol means**

- `S_max`: largest raw attention logit seen for a head in this training step.
- `τ`: safe ceiling (`τ = 100` in Kimi K2) preventing runaway logits and loss spikes.
- `γ = τ / S_max`: total shrink factor needed on the `Query × Key` dot product.
- `√γ`: **why square root?** Attention multiplies `W_Q` and `W_K` together, so scaling *each* matrix once by `√γ` shrinks their product by `√γ × √γ = γ`!

</div>
<div class="aisys-eq-box aisys-eq-box--example" markdown="1">

**Tiny number plug-in**

- **Head spikes:** `S_max = 400` above ceiling `τ = 100`.
- **Target shrink:** `γ = 100 / 400 = 0.25`.
- **Scale both weights:** `√0.25 = 0.5`, so multiply `W_Q` by `0.5` and `W_K` by `0.5`.
- **Result:** `0.5 × 0.5 = 0.25`, pulling `400 × 0.25 = 100` right back to ceiling `τ = 100`!

</div>
</div>
</div>

8. **The open-source plumbing.** DeepSeek also released the systems code behind these models: [`FlashMLA`](https://github.com/deepseek-ai/FlashMLA) (MLA decode kernels), [`DeepGEMM`](https://github.com/deepseek-ai/DeepGEMM) (`FP8` matrix math), [`DeepEP`](https://github.com/deepseek-ai/DeepEP) (MoE all-to-all over `NVLink`/`RDMA`), [`3FS`](https://github.com/deepseek-ai/3FS) (distributed storage), and [`DualPipe`](https://github.com/deepseek-ai/DualPipe) (overlapping forward and backward passes to hide idle pipeline bubbles). They live in layers `L4`–`L8` of the stack above.
{:start="8"}

<figure class="course-diagram course-diagram--wide">
  <div class="diagram-scroll" role="region" tabindex="0" aria-label="Sparse MoE routing and MuonClip QK-Clip stability diagram, scroll horizontally">
    <img src="../assets/diagrams/aisys-moe-and-muonclip.svg" alt="Left panel shows a token router activating 2 out of 8 experts and compares Dense 671B compute bars against 18x smaller DeepSeek-V3 and Kimi K2 bars. Right panel plots MuonClip capping attention logits at ceiling tau equals 100 instead of spiking to 400." width="960" height="450">
  </div>
  <figcaption><strong>Compute savings plus trillion-weight stability.</strong> Sparse <code>MoE</code> wakes only active experts per token, while <code>QK-Clip</code> rescales high-logit attention heads so trillion-parameter runs finish without loss spikes. <span class="screen-only">On a narrow screen, scroll sideways.</span> <a href="../assets/diagrams/aisys-moe-and-muonclip.svg">Open the diagram at full size</a>.</figcaption>
</figure>

<details markdown="1">
<summary>Text version of the diagram</summary>

Left (`1. Sparse MoE`): a router sends one token to only two active experts (`E2` and `E7`) out of eight. Horizontal bars compare dense `671B` pretraining cost (`≈ 6.0 × 10^25` ops) against DeepSeek-V3 (`37B` active, `≈ 3.3 × 10^24` ops, `18×` less) and Kimi K2 (`32B` active out of `1T` total, `≈ 3.0 × 10^24` ops). Right (`2. MuonClip / QK-Clip`): an unclipped attention head score climbs to `S_max = 400` and triggers a loss spike, whereas `QK-Clip` detects `S_max > τ = 100` and multiplies `W_Q` and `W_K` by `√γ = 0.5`, holding logits flat at `100` across `15.5T` tokens with zero loss spikes reported.

</details>

## NVIDIA examples: from weights to running agents

These projects give concrete examples of the five-node loop. Read the linked READMEs for architecture; installing this stack is optional.

| Project | Place in the loop | What to look for |
|---|---|---|
| [Megatron-LM](https://github.com/NVIDIA/Megatron-LM) | Build **weights** | How tensor, pipeline, data, context, and expert parallelism divide training work across GPUs |
| [Dynamo](https://github.com/ai-dynamo/dynamo) | Coordinate **serving** | Routing requests toward workers with reusable KV state, and scaling prefill and decode pools independently above engines such as vLLM or SGLang |
| [NeMo Gym](https://github.com/NVIDIA-NeMo/Gym) | Run **environments and grading** | [Part 2](ai-systems-02-rl-and-rollouts.md#nemo-gym-where-rollouts-meet-environments) connects tasks, agent interactions, and verifiers |
| [TimeTravelContainer](https://github.com/NVlabs/TimeTravelContainer) and [OpenShell](https://github.com/ai-openshell/openshell) | Branch **execution state** and enforce **access policy** | [Part 3](ai-systems-03-environments-state-roadmap.md#case-study-timetravelcontainer-and-openshell) separates live forks from security controls |

**Apply the bottleneck rule:** Megatron-LM changes training capacity; Dynamo changes serving capacity. If sandboxes still complete only `15` attempts/min, faster serving alone cannot raise verified throughput above `15`/min. Dynamo's KV-aware routing also does not make caches interchangeable between different models; that is the separate question below.

## Sharing reading work across different models

In [Visual inference engineering](inference-engineering.md), **prefix caching** saves work when two prompts start identically on the *same* model. What if an agent team uses *two different models*—say, Model A (a fast reader) reads a `64,000`-token codebase and hands off to Model B (a deeper coder)?

Normally, Model B cannot read Model A's KV scratchpad at all—its hidden-state vectors point in different directions. So Model B has to re-read all `64,000` tokens from raw text. Two breakthroughs published on **25 November 2026** tackle this edge directly:

1. **Plato's Key ([Stanford Hazy Research](https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key)) — the geometric "why":**
   Researchers tested 12 open models (8 families, 1.5B–27B) and discovered you can map Model A's hidden states straight into Model B's space by solving one exact closed-form Orthogonal Procrustes rotation `min_R ||A · R − B||_F` (keeping lengths and angles intact via `R^T · R = I`, plus one scalar scale `α`)—with *zero* gradient training! Across factual swaps, it hit `41%` median accuracy (vs. `55%` swapping a model's own state), retained `~99%` relative accuracy across `A → B → C` chains, and even unlocked "dark memories" stored inside weights.
2. **Speculative Encoding (Ramp Labs with Baseten: [code](https://github.com/b10-tv/speculative-encoding), [checkpoint](https://huggingface.co/RampPublic/speculative-encoding)) — the serving "how":**
   While a raw linear rotation proves the geometry lines up, production serving wants near-native accuracy. The team trained one shared **2.35B MoE translator** that turns a source model's hidden states into a target model's KV cache, served through vLLM. It covers **7 models from 4 families** (Qwen, Llama, Gemma, Ministral) in all `42` directions, reporting **96.9%** of native accuracy on documents up to `8,192` tokens, **4×–7.5× faster prefill** on `32K`–`128K` documents, and optional query-aware cache compression of `16×`, `64×`, or `128×`.

<figure class="course-diagram">
  <div class="diagram-scroll" role="region" tabindex="0" aria-label="Three ways different models share context diagram, scroll horizontally">
    <img src="../assets/diagrams/aisys-cross-model-kv.svg" alt="Row 1 shows Model A and Model B both reading 64k tokens. Row 2 shows Plato's Key rotating Model A's tilted axes to match Model B. Row 3 shows Speculative Encoding's 2.35B MoE translator skipping Model B's re-read." width="640" height="500">
  </div>
  <figcaption><strong>From geometry to fast serving.</strong> <em>Plato's Key</em> proves different models share rotated maps; <em>Speculative Encoding</em> trains a small translator to skip re-reading long text. <span class="screen-only">On a narrow screen, scroll sideways.</span> <a href="../assets/diagrams/aisys-cross-model-kv.svg">Open the diagram at full size</a>.</figcaption>
</figure>

<details markdown="1">
<summary>Text version of the diagram</summary>

Row 1 (Raw text): Model A reads 64k tokens, sends text, and Model B reads all 64k tokens again (100% baseline accuracy, double reading work). Row 2 (Plato's Key): a tilted coordinate frame in Model A rotates and scales with zero training into Model B's upright frame (~99% relative A→B→C chaining). Row 3 (Speculative Encoding): Model A reads once, passes hidden states through a 2.35B MoE translator, and Model B starts almost immediately (up to 7.5× prefill speedup reported, ~3.1% per-hop accuracy gap).

</details>

**Worked-by-hand catch (multi-hop drift):** Suppose one translation keeps `96.9%` (`0.969`) of native accuracy. Across `2` hops, `0.969 × 0.969 = 0.939` (`93.9%`). Across `6` chained hops without re-reading raw text, `0.969^6 ≈ 0.828` (`82.8%`). Fast prefill is a great win—as long as your grader checks the final answer!

<div class="aisys-eq" markdown="1">
<div class="aisys-eq-top">
  <span class="aisys-pill aisys-pill--navy">Formula · Cross-Model Rotation &amp; Multi-Hop Drift</span>
  <code class="aisys-eq-formula">min_R ||A · R − B||_F  (Rᵀ · R = I)   ·   acc_k = base_acc × 0.969^k</code>
</div>
<p class="aisys-eq-plain" markdown="1"><strong>Read it out loud:</strong> <em>Plato's Key</em> finds the best rigid turn <code>R</code> (plus scale) to line Model A's map up with Model B's map without stretching, while <em>Speculative Encoding</em> multiplies each hop's <code>96.9%</code> retention <code>k</code> times.</p>
<div class="aisys-eq-grid" markdown="1">
<div class="aisys-eq-box" markdown="1">

**What every symbol means**

- `A`, `B`: tables of hidden-state notes from Model A and Model B on the exact same text.
- `R` &amp; `Rᵀ · R = I`: an *orthogonal* rotation—turns Model A's axes like rotating a tourist map until North points straight up (`Rᵀ · R = I` prevents stretching or skewing).
- `||A · R − B||_F`: total gap across every cell between rotated `A` and `B` (solved in one closed-form algebra formula, zero gradient training).
- `base_acc × 0.969^k`: starting native accuracy multiplied by `0.969` for `k` chained cross-model handoffs.

</div>
<div class="aisys-eq-box aisys-eq-box--example" markdown="1">

**Tiny number plug-in**

- **2 hops (`0.969^2`):** from `100%` native (`1.0`), `0.969 × 0.969 = 0.939` (`93.9%`); from `94%` native, `0.94 × 0.939 = 88.3%`.
- **6 hops (`0.969^6`):** from `100%` native, `0.969^6 ≈ 0.828` (`82.8%`); from `94%` native, `0.94 × 0.828 ≈ 77.8%`—which is why graders check the final answer!

</div>
</div>
</div>

> **Pitfall:** *Speculative Encoding* is not *speculative decoding*. Speculative decoding ([Visual inference engineering](inference-engineering.md#speculative-decoding)) speeds up **writing** tokens on one model, using a small draft model plus exact verification. Speculative Encoding skips **re-reading** a document when handing it to a *different* model, and its output is approximate.

> **Checked:** Figures for DeepSeek (`V3`/`NSA`/`V3.2`/`Engram`), Moonshot AI (`Kimi K2`/`Kimi Linear`/`K2.5`), *Plato's Key*, and *Speculative Encoding* are author-reported paper and release results verified **27 November 2026**, not independently benchmarked on cluster hardware in this course.

## Lab: find the bottleneck and check multi-hop drift

Remember the pipeline law: `goodput <= min(inference, sandboxes, graders, learner)`. Use the visual bars below to see which pool caps the cluster, and test what happens when you scale the wrong pool or chain too many cross-model hops.

<div class="sim aisys-sim" id="sim-aisys-capacity" role="group" aria-label="Synthetic capacity and cross-model prefill explorer" markdown="1">

<p class="sim-title"><strong>Visual cluster bottleneck &amp; cross-model prefill explorer</strong></p>

<div class="sim-fallback" markdown="1">

**Worked example without JavaScript:** An RL cluster runs `40`/min inference GPUs, `15`/min sandboxes, `50`/min trusted graders, and `35`/min learner updates. Steady-state goodput is **`15`/min** (bottleneck: **sandboxes**). Adding `+20`/min GPUs leaves goodput stuck at `15`/min; adding `+20`/min sandboxes raises goodput to **`35`/min**. Separately, on a `64k`-token doc across `5` models (`94%` native accuracy), Speculative Encoding cuts synthetic prefill time from `5,760 ms` to `823 ms` (`7.0×` faster) with `88.3%` 2-hop accuracy (`0.969^2 × 94%`), whereas `6` chained hops decay to `77.8%`, triggering a drift warning.

</div>
</div>

**Explain after:** Without the bars, explain why adding inference GPUs left goodput at 15/min. Which stage would you measure first on a real cluster, and what would you count?

## Quick quiz

<details markdown="1">
<summary>Q1. Why must a crashed pretraining job restore its data-loader cursor alongside its weights?</summary>

If you restore only the weights, the training job loses track of which batches it already read—re-reading old examples or skipping new ones silently.

</details>

<details markdown="1">
<summary>Q2. In plain words, how do Plato's Key and Speculative Encoding complement each other?</summary>

*Plato's Key* shows the geometry works (different models' spaces line up via a closed-form rotation + scale with zero training). *Speculative Encoding* trains a small 2.35B MoE translator to make that cross-model transfer accurate and fast enough for real serving engines.

</details>

<details markdown="1">
<summary>Q3. Your sandboxes finish 15 tasks/min and GPUs finish 40/min. Should you buy more GPUs?</summary>

No. By the steady-state capacity law, completed work cannot exceed `15`/min until you speed up sandboxes (for example with warm pools or snapshots in Part 3).

</details>

**Next step in the story:** Now that our model can read a `64,000`-token Python repository quickly (and even hand off KV notes across models), [Part 2](ai-systems-02-rl-and-rollouts.md) follows the agent as it tries `4` candidate bug fixes in parallel and learns from real `pytest` passes and crashes.

## Sources

Checked **27 November 2026**: [DeepSeek-V3](https://arxiv.org/abs/2412.19437), [Native Sparse Attention](https://arxiv.org/abs/2502.11089), [DeepSeek-V3.2](https://arxiv.org/abs/2512.02556), [DeepSeek Engram](https://arxiv.org/abs/2601.07372), [DeepSeek FlashMLA](https://github.com/deepseek-ai/FlashMLA), [DeepEP](https://github.com/deepseek-ai/DeepEP), [DeepGEMM](https://github.com/deepseek-ai/DeepGEMM), [DualPipe](https://github.com/deepseek-ai/DualPipe), [3FS](https://github.com/deepseek-ai/3FS), [Kimi K2 &amp; MuonClip](https://arxiv.org/abs/2507.20534), [Kimi Linear](https://arxiv.org/abs/2510.26692), [Stanford Hazy Research — Plato's Key](https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key), [Speculative Encoding code](https://github.com/b10-tv/speculative-encoding), [Speculative Encoding checkpoint](https://huggingface.co/RampPublic/speculative-encoding), [TorchTitan](https://github.com/pytorch/torchtitan), [Megatron-LM](https://github.com/NVIDIA/Megatron-LM), [vLLM](https://github.com/vllm-project/vllm), [SGLang](https://github.com/sgl-project/sglang), [Dynamo](https://github.com/ai-dynamo/dynamo), [Mooncake](https://github.com/kvcache-ai/Mooncake), and [DataTrove](https://github.com/huggingface/datatrove).

<!-- {% endraw %} -->
