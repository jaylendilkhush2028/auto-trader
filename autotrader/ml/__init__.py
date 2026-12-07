"""Machine-learning strategy generator.

A small neural network (numpy MLP, no heavy dependencies) learns to predict
forward returns of liquid ETFs from price/volume features. The generator
randomly designs network + feature + trading-rule combinations, scores each
one on randomized, leak-safe date splits (purged + embargoed combinatorial CV
and random walk-forward windows), checks the best ones once on an untouched
recent holdout, and writes survivors to strategies/candidates/ml_*.py. From
there they go through the SAME backtest, Monte Carlo, black-day and 3-week
paper forward test as every other strategy.
"""
