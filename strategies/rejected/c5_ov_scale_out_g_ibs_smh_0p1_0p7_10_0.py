"""Backlog idea #16647 (ibs_reversion). Generated from research/backlog.jsonl.

Buy SMH when IBS < 0.1, sell when IBS > 0.7 or after 10 days With the scale out overlay (categories 463-489).
Why it might work: how a position is sized and exited can matter as much as the entry signal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 16647
    family = "ibs_reversion"
    description = "Buy SMH when IBS < 0.1, sell when IBS > 0.7 or after 10 days With the scale out overlay (categories 463-489)."
    source = "see the rule's docstring"
    symbols = ["SMH"]
    trade_symbols = []
    params = {'entry': 0.1, 'exit': 0.7, 'max_hold': 10, 'trend': 0}
    overlays = ['scale_out']
