# The robot

Each file does one job and none of them needs a notebook.

| File | What it does |
| --- | --- |
| [`energy.py`](energy.py) | The battery a trip needs and whether the robot may leave |
| [`agents.py`](agents.py) | A robot with rules only and one with a memory that can expire |
| [`control.py`](control.py) | Holding wheel speed when a ramp starts |
| [`route.py`](route.py) | Which way to go with the safety checks first. Also the motor's own gate |
| [`logic.py`](logic.py) | The same junction as facts and rules, proved three ways |
| [`missions.py`](missions.py) | Makes up the missions and knows the true answers |
| [`neuron.py`](neuron.py) | One artificial neuron, trained by hand |
| [`ask.py`](ask.py) | Go, ask or stop and what each mistake costs |
| [`digits.py`](digits.py) | Handwritten digits that can be moved |
| [`charts.py`](charts.py) | One look for every chart |

The reasons behind them are in [docs/design.md](../docs/design.md).
