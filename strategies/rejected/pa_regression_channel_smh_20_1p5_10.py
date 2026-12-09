"""Backlog idea #12995 (regression_channel). Generated from research/backlog.jsonl.

[35 Linear regression channel] Buy a close below the lower 2-sd channel of a rising regression line, exit at the line. On SMH (daily), settings {'n': 20, 'k': 1.5, 'max_hold': 10}.
Why it might work: prices of closely related assets, or a price and its own average, are pulled back together by arbitrage capital.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12995
    family = "regression_channel"
    description = "[35 Linear regression channel] Buy a close below the lower 2-sd channel of a rising regression line, exit at the line. On SMH (daily), settings {'n': 20, 'k': 1.5, 'max_hold': 10}."
    source = "Raff regression channel; Kaufman, 'Trading Systems and Methods' (6th ed.)"
    symbols = ["SMH"]
    trade_symbols = []
    params = {'n': 20, 'k': 1.5, 'max_hold': 10}
    overlays = []
