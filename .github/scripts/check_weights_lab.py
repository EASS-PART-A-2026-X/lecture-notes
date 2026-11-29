"""Execute the optional weights-to-work teaching lab with no external dependencies.

Checks real process outcomes and learning/sampling invariants. Does not run
upstream models, browser applications, Linux guests, assembly, or KVM.
"""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
LAB = ROOT / "assets/labs/weights-to-work"


def run(script, *arguments, expected_exit=0):
    env = os.environ.copy()
    env.pop("PYTHONPATH", None)
    result = subprocess.run(
        [sys.executable, str(LAB / script), *map(str, arguments)],
        cwd=ROOT,
        env=env,
        text=True,
        capture_output=True,
        timeout=30,
        check=False,
    )
    if result.returncode != expected_exit:
        raise AssertionError(
            f"{script}: expected exit {expected_exit}, got {result.returncode}\n"
            f"{result.stdout}\n{result.stderr}"
        )
    return result


def main():
    broken = json.loads(run(
        "verify.py", "--implementation", LAB / "starter", "--stage", "v1",
        expected_exit=1,
    ).stdout)
    assert (broken["tests_run"], broken["failures"], broken["errors"]) == (7, 6, 0)
    assert broken["test_files_unchanged"]

    fixed = json.loads(run(
        "verify.py", "--implementation", LAB / "reference", "--stage", "v2",
    ).stdout)
    assert (fixed["tests_run"], fixed["failures"], fixed["errors"]) == (19, 0, 0)
    assert fixed["test_files_unchanged"]

    with tempfile.TemporaryDirectory(prefix="eass-weights-") as directory:
        workspace = Path(directory)
        model = workspace / "toy.json"
        training = run("tiny_lm.py", "train", "--steps", "400", "--out", model)
        summary = json.loads(training.stdout.splitlines()[-1])
        assert summary["parameters"] == 676
        assert summary["final_nll"] < summary["initial_nll"] - 0.5
        before = hashlib.sha256(model.read_bytes()).hexdigest()
        sampling = run("tiny_lm.py", "sample", "--model", model, "--seed", "7")
        assert json.loads(sampling.stdout.splitlines()[-1])["weights_file_unchanged"]
        assert hashlib.sha256(model.read_bytes()).hexdigest() == before

        fixtures = json.loads(run("policy_experiment.py", "fixtures").stdout)
        assert len(fixtures) == 12
        assert {case["id"] for case in fixtures} == set(range(12))
        baseline = json.loads(run("policy_experiment.py", "baseline").stdout)
        assert baseline["metrics"]["correct"] == 12
        assert baseline["metrics"]["critical_correct"] == 8

        answers = workspace / "answers.json"
        answers.write_text(json.dumps({str(i): "fire" for i in range(12)}))
        weak = json.loads(run("policy_experiment.py", "evaluate", "--answers", answers).stdout)
        assert (weak["correct"], weak["critical_correct"]) == (1, 0)
        answers.write_text("{}")
        missing = json.loads(run("policy_experiment.py", "evaluate", "--answers", answers).stdout)
        assert missing["invalid_or_missing"] == 12
        answers.write_text("[]")
        run("policy_experiment.py", "evaluate", "--answers", answers, expected_exit=2)

    assert 987654321 * 123456789 == 121932631112635269
    print("PASS: optional class lab - intentional baseline, 19 reference cases, "
          "real toy training, sampling invariance, and policy scoring (stdlib only)")


if __name__ == "__main__":
    main()
