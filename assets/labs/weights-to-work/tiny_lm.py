"""A real trained character bigram model. This is not a Transformer or Qwen.

Pure standard library. Training changes logits; sampling reads them only.
The repeated original corpus is intentionally easy and has narrow scope.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import random

CORPUS = (
    "the model reads a token. the engine computes a score.\n"
    "the agent chooses a tool. the tool returns an observation.\n"
    "the worker runs the code. the test checks the result.\n"
    "we train on examples. we evaluate on separate examples.\n"
    "a cache stores work. a log records an action.\n"
    "the product serves a person. the factory verifies a change.\n"
) * 30


def probabilities(row):
    peak = max(row)
    weights = [math.exp(value - peak) for value in row]
    total = sum(weights)
    return [value / total for value in weights]


def nll(logits, pairs):
    return sum(-math.log(max(probabilities(logits[x])[y], 1e-300))
               for x, y in pairs) / len(pairs)


def sample(logits, vocab, prompt, length, seed):
    rng = random.Random(seed)
    mapping = {c: i for i, c in enumerate(vocab)}
    if not prompt or any(c not in mapping for c in prompt):
        raise ValueError("prompt must use nonempty characters from the model vocabulary")
    output = prompt
    current = mapping[prompt[-1]]
    for _ in range(length):
        current = rng.choices(range(len(vocab)), weights=probabilities(logits[current]))[0]
        output += vocab[current]
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="mode", required=True)
    train = sub.add_parser("train")
    train.add_argument("--steps", type=int, default=400)
    train.add_argument("--batch", type=int, default=64)
    train.add_argument("--lr", type=float, default=8.0)
    train.add_argument("--seed", type=int, default=42)
    train.add_argument("--out", type=Path, default=Path("runs/toy_model.json"))
    generate = sub.add_parser("sample")
    generate.add_argument("--model", type=Path, required=True)
    generate.add_argument("--prompt", default="the ")
    generate.add_argument("--length", type=int, default=180)
    generate.add_argument("--seed", type=int, default=7)
    args = parser.parse_args()
    if args.mode == "sample":
        before = hashlib.sha256(args.model.read_bytes()).hexdigest()
        model = json.loads(args.model.read_text())
        print(sample(model["logits"], model["vocab"], args.prompt, args.length, args.seed))
        after = hashlib.sha256(args.model.read_bytes()).hexdigest()
        print(json.dumps({"weights_file_unchanged": before == after}))
        return
    if args.steps < 1 or args.batch < 1 or args.lr <= 0:
        parser.error("steps, batch and lr must be positive")
    rng = random.Random(args.seed)
    vocab = sorted(set(CORPUS))
    ids = [vocab.index(c) for c in CORPUS]
    split = int(len(ids) * 0.9)
    training = list(zip(ids[:split-1], ids[1:split]))
    validation = list(zip(ids[split:-1], ids[split+1:]))
    logits = [[0.0 for _ in vocab] for _ in vocab]
    initial = nll(logits, validation)
    for step in range(1, args.steps + 1):
        # Cross-entropy gradient for each sampled transition:
        # d loss / d logit[j] = p[j] - indicator(j == target).
        gradient = [[0.0 for _ in vocab] for _ in vocab]
        for _ in range(args.batch):
            x, y = rng.choice(training)
            probs = probabilities(logits[x])
            for j, probability in enumerate(probs):
                gradient[x][j] += probability - (j == y)
        for x in range(len(vocab)):
            for j in range(len(vocab)):
                logits[x][j] -= args.lr * gradient[x][j] / args.batch
        if step == 1 or step % 100 == 0 or step == args.steps:
            print(json.dumps({"step": step, "validation_nll": round(nll(logits, validation), 6)}))
    final = nll(logits, validation)
    model = {"kind": "character_bigram", "vocab": vocab, "logits": logits,
             "seed": args.seed, "steps": args.steps,
             "initial_validation_nll": initial, "final_validation_nll": final,
             "limitation": "Repeated toy corpus; evaluates local next-character statistics only."}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(model, indent=2) + "\n")
    print(json.dumps({"saved": str(args.out), "parameters": len(vocab)**2,
                      "initial_nll": initial, "final_nll": final}))


if __name__ == "__main__":
    main()
