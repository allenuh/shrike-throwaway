# shrike-throwaway

Invented sample code for an end-to-end test of
[Shrike](https://github.com/allenuh/shrike). It is not a real project. Nothing here
should be run or reused.

## Test pull request

The `add-restock-report` branch plants known defects. Open a pull request from it into
`main` while Shrike's live services are running, and compare the review with this key.

| File | Defect | Who should catch it |
| --- | --- | --- |
| `pantry/report.py` | `restock_plan(..., plan=[])` mutable default argument | Ruff `B006` |
| `pantry/report.py` | `summarize` returns the undefined name `lines_out` | Ruff `F821` |
| `pantry/report.py` | `average_quantity` divides by `len(items) - 1` instead of `len(items)` | Model only |
| `pantry/cli.py` | `eval(input(...))` on user input | Model (`unsafe-eval-input`) |
| `pantry/format.py` | No defect; checks for false positives | Nobody |
