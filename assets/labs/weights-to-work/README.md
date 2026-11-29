# Weights to verified work · optional lab

Use Python 3 and its standard library. Run the commands from the repository root, in the same shell. The [class guide](../../../guides/weights-to-verified-work.md) includes the game observation, instructor prompts and worked answers.

## Repair a checkout calculation

Read the [price calculation specification](starter/SPEC.md). Make a disposable copy, then run the seven public examples against it.

```sh
lab=assets/labs/weights-to-work
work=$(mktemp -d)
cp "$lab/starter/checkout.py" "$work/"
python3 "$lab/verify.py" --implementation "$work" --stage v1
```

The starter fails six examples. Choose one failure and calculate the expected price by hand. Edit the copy in your temporary directory, rerun V1, then run V2 to check input validation and rounding across a basket.

```sh
python3 "$lab/verify.py" --implementation "$work" --stage v2
```

Save the JSON summary with the [evidence template](evidence_template.json). After your attempt, compare the [public reference](reference/checkout.py) and explain how it handles a half cent. V2 runs 19 cases.

## Train and sample a small model

```sh
python3 "$lab/tiny_lm.py" train --steps 400 --out "$work/model.json"
python3 "$lab/tiny_lm.py" sample --model "$work/model.json" --seed 7
```

Record the initial and final validation loss. Sample again with another seed and inspect the weights-file check. Which operation changed the saved parameters?

## Score a game controller

```sh
python3 "$lab/policy_experiment.py" fixtures
python3 "$lab/policy_experiment.py" baseline
```

Write a JSON object mapping fixture IDs to actions (for example, `{"0":"wait"}`). Score it with `python3 "$lab/policy_experiment.py" evaluate --answers "$work/answers.json"` after saving it there. Compare overall and threat-case results. These twelve classroom observations let teams compare controllers on identical inputs.
