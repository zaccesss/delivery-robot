# Tests

[`test_robot.py`](test_robot.py) has 21 tests and needs nothing beyond the packages the robot itself uses.

```bash
python -m unittest discover -s tests
```

The ones worth knowing about:

- The three ways of proving something are compared on every possible set of starting facts.
- Nothing outranks a stop and the motor ignores every word it does not know.
- The made-up labels follow the true chance they were drawn from.
- The limits found by searching match the ones worked out on paper when the chance can be trusted.

The notebooks are checked by running them from top to bottom with [`notebooks/run.py`](../notebooks/run.py).
