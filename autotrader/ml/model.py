"""A tiny, deterministic feed-forward neural network in numpy (binary classifier)."""
from __future__ import annotations

import numpy as np


class MLP:
    def __init__(self, hidden=(16,), l2=1e-3, lr=3e-3, epochs=30, batch=512, seed=0):
        self.hidden, self.l2, self.lr = tuple(hidden), l2, lr
        self.epochs, self.batch, self.seed = epochs, batch, seed

    def _forward(self, X):
        acts = [X]
        a = X
        for W, b in zip(self.W[:-1], self.b[:-1]):
            a = np.tanh(a @ W + b)
            acts.append(a)
        z = a @ self.W[-1] + self.b[-1]
        return acts, 1 / (1 + np.exp(-np.clip(z[:, 0], -30, 30)))

    def fit(self, X: np.ndarray, y: np.ndarray) -> "MLP":
        rng = np.random.default_rng(self.seed)
        sizes = [X.shape[1], *self.hidden, 1]
        self.W = [rng.normal(0, np.sqrt(2 / (a + b)), (a, b)) for a, b in zip(sizes[:-1], sizes[1:])]
        self.b = [np.zeros(b) for b in sizes[1:]]
        params = self.W + self.b
        m = [np.zeros_like(p) for p in params]
        v = [np.zeros_like(p) for p in params]
        b1, b2, eps, t = 0.9, 0.999, 1e-8, 0
        n = len(X)
        for _ in range(self.epochs):
            order = rng.permutation(n)
            for s in range(0, n, self.batch):
                idx = order[s:s + self.batch]
                xb, yb = X[idx], y[idx]
                acts, p = self._forward(xb)
                delta = ((p - yb) / len(idx))[:, None]
                gW, gb = [None] * len(self.W), [None] * len(self.b)
                for k in range(len(self.W) - 1, -1, -1):
                    gW[k] = acts[k].T @ delta + self.l2 * self.W[k]
                    gb[k] = delta.sum(axis=0)
                    if k:
                        delta = (delta @ self.W[k].T) * (1 - acts[k] ** 2)
                t += 1
                for i, (p_, g) in enumerate(zip(params, gW + gb)):
                    m[i] = b1 * m[i] + (1 - b1) * g
                    v[i] = b2 * v[i] + (1 - b2) * g * g
                    p_ -= self.lr * (m[i] / (1 - b1 ** t)) / (np.sqrt(v[i] / (1 - b2 ** t)) + eps)
        return self

    def predict_proba(self, X: np.ndarray) -> np.ndarray:
        return self._forward(X)[1]


class Ensemble:
    """Standardize on the training rows only, then average a few differently-seeded nets."""

    def __init__(self, params: dict, seed: int):
        self.params, self.seed = params, seed

    def fit(self, X, y):
        self.mu = X.mean(axis=0)
        self.sd = X.std(axis=0)
        self.sd[self.sd == 0] = 1.0
        Z = self._z(X)
        p = self.params
        self.nets = [MLP(p["hidden"], p["l2"], p.get("lr", 3e-3), p["epochs"], p.get("batch", 512),
                         self.seed + 7919 * k).fit(Z, y) for k in range(p["n_models"])]
        return self

    def _z(self, X):
        return np.clip((X - self.mu) / self.sd, -5, 5)

    def predict_proba(self, X):
        Z = self._z(X)
        return np.mean([n.predict_proba(Z) for n in self.nets], axis=0)
