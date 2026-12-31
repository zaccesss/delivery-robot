# Results

These come from the saved notebooks: Python 3.12, NumPy 2.5, scikit-learn 1.9 and TensorFlow 2.21 on a Mac. Everything is seeded. Notebook 5 can still move by a point or two on another computer because TensorFlow does its sums in a different order there.

## Holding speed on a ramp

The target is 0.80 m/s.

| Controller | Speed after 27 steps of ramp | Drive |
| --- | --- | --- |
| Fixed drive | 0.500 | 40.0% |
| Error now | 0.650 | 47.5% |
| Error now and so far | 0.790 and still closing | 54.6% |

## Who will need help

Every model studied the same 2,400 missions and was tested on another 800, of which 251 needed help.

| Model | Right | Missed | False alarms |
| --- | --- | --- | --- |
| Decision tree | 81.2% | 101 | 49 |
| Nearest 15 | 85.4% | 75 | 42 |
| One neuron | 77.2% | 125 | 57 |
| Small network | 86.4% | 57 | 52 |
| Knowing the true chance | about 88% | | |

## Go, ask or stop

Going and getting stuck costs 10 minutes, asking costs 1 and stopping for nothing costs 3. Limits were chosen on 800 spare missions and scored on 800 others. The last two columns repeat the score on 20 fresh sets of 800 with nothing chosen again.

| Way of deciding | Minutes each | Stranded | Minutes each, 20 sets | Stranded, 20 sets |
| --- | --- | --- | --- | --- |
| Always ask | 1.00 | 0 | | |
| Yes or no at 50% | 0.91 | 57 | 0.89 | 57 (50 to 69) |
| Yes or no, best limit | 0.76 | 26 | 0.73 | 26 (18 to 38) |
| Three answers, limits found | 0.61 | 24 | 0.57 | 22 (14 to 32) |
| Three answers, on paper | 0.53 | 9 | 0.54 | 10 (5 to 15) |
| Knowing the true chance | 0.48 | 9 | | |

It asks a person on about a third of missions to get there. If asking cost two minutes, a third answer would no longer pay on these missions and at three it would never be used.

## Reading a digit

| Moved right by | Filters | Pixels |
| --- | --- | --- |
| 0 | 98% | 97% |
| 1 pixel | 93% | 84% |
| 2 pixels | 68% | 53% |
| 3 pixels | 38% | 35% |
| 4 pixels | 26% | 18% |

At four pixels, most of the wrong answers came with more than 90% confidence. Only answering when sure did not help.

## What this does not prove

- The missions and the costs are invented. The networks were tested in the same made-up world they learned from, which is the easiest exam there is.
- A small gap between two models could be luck. The 20 sets are there for the claim that matters and not for every row.
- Nothing here is ready to make a safety decision. It is a way of finding out what to test on a real robot.
