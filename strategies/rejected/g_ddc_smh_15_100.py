"""Backlog idea #3638 (drawdown_control). Generated from research/backlog.jsonl.

Hold SMH, step out after a 15% drop from the 1-year high until price retakes the 100-day average
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3638
    family = "drawdown_control"
    description = "Hold SMH, step out after a 15% drop from the 1-year high until price retakes the 100-day average"
    source = "Grossman & Zhou, 'Optimal investment strategies for controlling drawdowns' (Math. Finance 1993) https://doi.org/10.1111/j.1467-9965.1993.tb00044.x"
    symbols = ["SMH"]
    trade_symbols = []
    params = {'max_dd': 0.15, 'reentry': 100}
    overlays = []
