"""Backlog idea #12999 (regression_channel). Generated from research/backlog.jsonl.

[35 Linear regression channel] Buy a close below the lower 2-sd channel of a rising regression line, exit at the line. On UPRO (daily), settings as published.
Why it might work: prices of closely related assets, or a price and its own average, are pulled back together by arbitrage capital.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12999
    family = "regression_channel"
    description = "[35 Linear regression channel] Buy a close below the lower 2-sd channel of a rising regression line, exit at the line. On UPRO (daily), settings as published."
    source = "Raff regression channel; Kaufman, 'Trading Systems and Methods' (6th ed.)"
    symbols = ["UPRO"]
    trade_symbols = []
    params = {}
    overlays = []
