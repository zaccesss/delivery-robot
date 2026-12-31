# Contributing

Thanks for looking at this project. Corrections, clearer explanations, tests for a case I missed and new questions for the robot are all welcome. For anything larger, open an issue first so we can agree on it before you spend time on it.

## Set up

The [README](README.md#run-it) has the commands. Only notebook 5 needs TensorFlow.

## Where things go

| Path | What belongs there |
| --- | --- |
| `robot/` | Code that works without a notebook |
| `notebooks/` | The questions, the charts and what they mean |
| `tests/` | One class for each file in `robot/` |
| `docs/` | Why it is built this way and every number it claims |

## What must stay true

- A person pressing stop outranks everything.
- Not knowing is never treated as clear.
- Limits and settings are never chosen on the missions used for the final score.
- Data is made up by `robot/missions.py` or comes with a library. No real person's trips go in here.

> [!IMPORTANT]
> A new number changes the words around it. If you run a notebook again and a result moves, check the text beside it, [docs/results.md](docs/results.md) and the README.

## Branches and commits

Branch from `main` with a short prefix, such as `feat/changing-weather`, `fix/memory-age` or `docs/ramp-notes`.

Commit subjects take the form `type: what it does`, in 72 characters or fewer:

```text
feat: let the paths change during the day
fix: count a missing reading before using the memory
docs: explain the two limits
```

## Before you open a pull request

- `python -m unittest discover -s tests` passes.
- `python notebooks/run.py` finishes for the notebooks you touched, saved with `--save`.
- The change has a line in [CHANGELOG.md](CHANGELOG.md) under `Unreleased`.

## Using AI

AI tools are welcome within my [AI policy](https://github.com/zaccesss/ai-policy), also [on my site](https://isaacadjei.me/ai-policy). **Every pull request must say how AI was used, even when the answer is None.** Write your own issue and pull request titles and descriptions, understand everything you submit and test it before you open it.

## The full guide

> [!NOTE]
> My general guide is in [zaccesss/contribute](https://github.com/zaccesss/contribute) and on [my site](https://isaacadjei.me/contribute). This file takes precedence where the two differ. Everyone taking part follows the [code of conduct](CODE_OF_CONDUCT.md).
