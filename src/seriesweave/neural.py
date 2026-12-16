"""Small nonlinear interaction test. Never imported by the workbench."""

import math
from collections.abc import Sequence
from random import Random

from .intake import require
from .learning import sigmoid
from .residual import SEED

WIDTH = 4 * 8 + 5


def hidden(weights: Sequence[float], x: tuple[float, ...]):
    inputs = (*x, 1.0)
    return tuple(
        math.tanh(math.sumprod(weights[j : j + 8], inputs)) for j in range(0, 32, 8)
    )


def network(weights: Sequence[float]):
    require(len(weights) == WIDTH and all(math.isfinite(v) for v in weights), "network")

    def predict(x: tuple[float, ...]):
        return sigmoid(math.sumprod(weights[-5:], (*hidden(weights, x), 1.0)))

    return predict


def gradient(weights: Sequence[float], data: list[tuple[tuple[float, ...], int]]):
    out = [0.0] * WIDTH
    for x, y in data:
        a = hidden(weights, x)
        delta = sigmoid(math.sumprod(weights[-5:], (*a, 1.0))) - y
        out[-1] += delta
        for i, z in enumerate(a):
            out[32 + i] += delta * z
            back = delta * weights[32 + i] * (1.0 - z * z)
            for j, v in enumerate((*x, 1.0)):
                out[8 * i + j] += back * v
    return [d / len(data) for d in out]


def train(data: list[tuple[tuple[float, ...], int]]):
    rng = Random(SEED)
    w = [rng.uniform(-0.5, 0.5) for _ in range(WIDTH)]
    for _ in range(300):
        grad = gradient(w, data)
        w = [v - 0.8 * g for v, g in zip(w, grad, strict=True)]
    return tuple(w)
