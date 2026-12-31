# Notebooks

Read them in order. Each one stands on its own if you only want one.

| Notebook | Needs |
| --- | --- |
| [`01_rules_and_memory.ipynb`](01_rules_and_memory.ipynb) | |
| [`02_proving_it.ipynb`](02_proving_it.ipynb) | |
| [`03_patterns_without_labels.ipynb`](03_patterns_without_labels.ipynb) | |
| [`04_who_will_need_help.ipynb`](04_who_will_need_help.ipynb) | |
| [`05_reading_a_digit.ipynb`](05_reading_a_digit.ipynb) | TensorFlow |
| [`06_when_to_ask.ipynb`](06_when_to_ask.ipynb) | |

[`run.py`](run.py) runs them from the command line and stops at the first error:

```bash
python notebooks/run.py            # all six
python notebooks/run.py 01 06      # only these
python notebooks/run.py --save 06  # and keep the new output
```

Running one also draws its charts again in [`images/`](../images).
