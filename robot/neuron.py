"""One artificial neuron, trained by hand."""

import numpy as np


def train_neuron(x, answers, passes=100, seed=0):
    """Returns the weights and the mistakes made in every pass. The first weight is the bias."""
    x = np.column_stack([np.ones(len(x)), x])
    weights = np.zeros(x.shape[1])
    order = np.random.default_rng(seed)
    mistakes = []
    for _ in range(passes):
        wrong = 0
        for i in order.permutation(len(x)):
            miss = answers[i] - int(weights @ x[i] >= 0)
            weights += miss * x[i]                 # no change when it was right
            wrong += abs(miss)
        mistakes.append(int(wrong))
    return weights, mistakes


def ask_neuron(weights, x):
    return (weights[0] + np.asarray(x) @ weights[1:] >= 0).astype(int)
