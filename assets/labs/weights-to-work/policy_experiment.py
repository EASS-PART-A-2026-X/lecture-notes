"""Original classroom fixture, not a reproduction of Tesseracted's game.

The same 12 situations have numeric and semantic representations. The
rule baseline is deliberately exact for this specified policy.
"""
import argparse
import json
from pathlib import Path

ACTIONS = {"left", "right", "fire", "wait"}


def cases():
    rows = []
    for threat in ["none", "left", "right"]:
        for target in ["none", "left", "center", "right"]:
            raw = {"ship_x": 50, "shot_x": {"none": None, "left": 45, "right": 55}[threat],
                   "target_x": {"none": None, "left": 20, "center": 50, "right": 80}[target]}
            rows.append({"id": len(rows), "raw": raw,
                         "semantic": {"threat": threat, "target": target}})
    return rows


def baseline(observation):
    threat, target = observation["threat"], observation["target"]
    if threat == "left":
        return "right"
    if threat == "right":
        return "left"
    return {"none": "wait", "left": "left", "center": "fire", "right": "right"}[target]


def evaluate(answers):
    expected_keys = {str(c["id"]) for c in cases()}
    extra = set(answers) - expected_keys
    if extra:
        raise ValueError("unexpected case ids: " + ", ".join(sorted(extra)))
    correct = critical_correct = critical_count = invalid = 0
    for case in cases():
        answer = answers.get(str(case["id"]))
        valid = isinstance(answer, str) and answer in ACTIONS
        invalid += not valid
        match = valid and answer == baseline(case["semantic"])
        correct += match
        if case["semantic"]["threat"] != "none":
            critical_count += 1
            critical_correct += match
    return {"correct": correct, "total": 12, "invalid_or_missing": invalid,
            "critical_correct": critical_correct, "critical_total": critical_count,
            "rule_agreement": correct / 12,
            "critical_rule_agreement": critical_correct / critical_count,
            "extra_ids": sorted(extra)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["fixtures", "baseline", "evaluate"])
    parser.add_argument("--answers", type=Path)
    args = parser.parse_args()
    if args.mode == "fixtures":
        print(json.dumps(cases(), indent=2))
    elif args.mode == "baseline":
        answers = {str(case["id"]): baseline(case["semantic"]) for case in cases()}
        print(json.dumps({"answers": answers, "metrics": evaluate(answers)}, indent=2))
    else:
        if args.answers is None:
            parser.error("evaluate requires --answers")
        answers = json.loads(args.answers.read_text())
        if not isinstance(answers, dict):
            parser.error("answers must be a JSON object mapping ids to actions")
        print(json.dumps(evaluate(answers), indent=2))


if __name__ == "__main__":
    main()
