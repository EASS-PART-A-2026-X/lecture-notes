"""Run teacher-owned tests against one explicitly chosen implementation."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parent


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--implementation", default=str(ROOT / "starter"))
    parser.add_argument("--stage", choices=["v1", "v2"], default="v1")
    args = parser.parse_args()
    implementation = Path(args.implementation).resolve()
    if not implementation.is_absolute() or not (implementation / "checkout.py").is_file():
        parser.error("implementation must contain checkout.py")
    sys.path.insert(0, str(implementation))
    test_paths = [ROOT / "tests/test_checkout.py"]
    if args.stage == "v2":
        test_paths.append(ROOT / "tests/test_validation.py")
    if any(not path.is_file() for path in test_paths):
        parser.error("required learning tests are missing from the lab directory")
    before = {str(p.relative_to(ROOT)): sha256(p) for p in test_paths}
    suite = unittest.TestSuite()
    for index, path in enumerate(test_paths):
        spec = importlib.util.spec_from_file_location(f"contract_{index}", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        suite.addTests(unittest.defaultTestLoader.loadTestsFromModule(module))
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    after = {str(p.relative_to(ROOT)): sha256(p) for p in test_paths}
    summary = {
        "stage": args.stage,
        "tests_run": result.testsRun,
        "failures": len(result.failures),
        "errors": len(result.errors),
        "test_files_unchanged": before == after,
        "implementation_sha256": sha256(implementation / "checkout.py"),
        "test_sha256": after,
    }
    print(json.dumps(summary, indent=2))
    # A hash comparison detects accidental edits during this run only. It is
    # not a security boundary against code running with the same OS privileges.
    return 0 if result.wasSuccessful() and before == after else 1


if __name__ == "__main__":
    raise SystemExit(main())
