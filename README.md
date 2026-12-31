# Delivery Robot

A simulated campus delivery robot in Python that learns when to stop and ask a person for help.

[![Tests](https://github.com/zaccesss/delivery-robot/actions/workflows/tests.yml/badge.svg)](https://github.com/zaccesss/delivery-robot/actions/workflows/tests.yml)
[![Release](https://img.shields.io/github/v/release/zaccesss/delivery-robot?label=release)](https://github.com/zaccesss/delivery-robot/releases/latest)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-green.svg)](LICENSE)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25856755-blue.svg)](https://doi.org/10.5281/zenodo.25856755)

A robot that never asks for help is dangerous and one that always asks is useless. This project works on the space between the two. The same small robot goes from fixed rules to logic to learning, with one question all the way through: when should it ask?

![Two bar charts. Minutes lost on each mission: always ask 1.00, yes or no at 50 percent 0.91, best yes or no 0.76, three answers with limits found 0.61, three answers on paper 0.53 and knowing the true chance 0.48. Robots stranded out of 800, in the same order: 0, 57, 26, 24, 9 and 9](images/when-to-ask.png)

A plain yes or no leaves about 57 robots in 800 stranded. Letting it say "ask a person" as well brings that down to about 10. Over 20 fresh sets of missions it never went above 15. "On paper" means the limits were worked out from what each mistake costs, before the robot saw a single mission.

> [!NOTE]
> There is no real robot. Every mission here is made up by [`robot/missions.py`](robot/missions.py), which means the true answer is always known and every method can be checked against it. It also means none of this is proof about a real campus.

## The notebooks

Each one opens on GitHub with its results already in it.

| Notebook | The question | What came out |
| --- | --- | --- |
| [1. Rules and a memory](notebooks/01_rules_and_memory.ipynb) | What if the sensor goes quiet? | A memory removes every wait, then walks the long way because nobody told it the path had opened |
| [2. Proving it](notebooks/02_proving_it.ipynb) | Can it say why? | Three steps where checking everything takes 65,536. A no names the missing fact |
| [3. Patterns without labels](notebooks/03_patterns_without_labels.ipynb) | What kinds of mission are there? | Three kinds and all six odd ones found, with the answers hidden until the end |
| [4. Who will need help?](notebooks/04_who_will_need_help.ipynb) | Can it tell before it leaves? | The small network misses 57 of 251. A hundred times the size only memorises |
| [5. Reading a digit](notebooks/05_reading_a_digit.ipynb) | Can it find the right locker? | 98% right. Move the picture four pixels and it drops to 26%, still sure of itself |
| [6. When to ask](notebooks/06_when_to_ask.ipynb) | Go, stop or ask? | The chart above |

```mermaid
flowchart LR
    M[A mission] --> N[Small network]
    N --> P{Chance of trouble}
    P -->|low| G[Go]
    P -->|in between| A[Ask a person]
    P -->|high| S[Stop]
    C[What each mistake costs] -->|sets the two limits| P
```

| A bigger network memorises | Three kinds of mission |
| --- | --- |
| ![Two line graphs of error over 100 passes. With 257 numbers both lines level out near 0.3. With 25,729 the error on unseen missions climbs from 0.3 to above 0.9](images/memorising.png) | ![Scatter graph of payload against distance with three clear groups and six red crosses that belong to none](images/groups.png) |

## Run it

You need Python 3.11 or newer.

```bash
git clone https://github.com/zaccesss/delivery-robot.git
cd delivery-robot
python -m venv .venv && source .venv/bin/activate
pip install -e ".[notebooks]"

python -m unittest discover -s tests       # 21 tests in under a second
python notebooks/run.py 01 02 03 04 06     # five of the notebooks
```

On Windows the third line ends with `.venv\Scripts\activate`. Notebook 5 also needs TensorFlow, which is a large download: `pip install -e ".[notebooks,digits]"`.

The decision itself is short enough to try on its own:

```python
from robot.ask import Costs, decide, limits_on_paper

go_below, stop_above = limits_on_paper(Costs(stranded=10, asked=1, needless_stop=3))
print(decide([0.04, 0.35, 0.90], go_below, stop_above))      # ['GO' 'ASK' 'STOP']
```

## Documentation

| File | What it covers |
| --- | --- |
| [docs/design.md](docs/design.md) | The choices behind the robot, the made-up missions and the three answers |
| [docs/results.md](docs/results.md) | Every number, how it was checked and what it does not prove |
| [robot/](robot) | What each part of the code does |
| [CHANGELOG.md](CHANGELOG.md) | What changed in each version |

## Contributing and support

Fixes, tests and better questions are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md). [SUPPORT.md](SUPPORT.md) answers the common questions and says how to reach me. Everyone taking part follows the [code of conduct](CODE_OF_CONDUCT.md) and security problems go through [SECURITY.md](SECURITY.md).

To cite this project, use "Cite this repository" on GitHub or [CITATION.cff](CITATION.cff).

## Licence

[MIT](LICENSE). The handwritten digits come with scikit-learn and are not in this repository. They are the [Optical Recognition of Handwritten Digits](https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits) set from the UCI Machine Learning Repository.
