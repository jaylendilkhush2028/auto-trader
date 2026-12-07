"""Backlog idea #207 (drawdown_control). Generated from research/backlog.jsonl.

Hold, but step out after a 10% drawdown from the 1-year high until price retakes the 50-day on Faber's 5 asset classes.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 207
    family = "drawdown_control"
    description = "Hold, but step out after a 10% drawdown from the 1-year high until price retakes the 50-day on Faber's 5 asset classes."
    source = "Grossman & Zhou, 'Optimal investment strategies for controlling drawdowns' (Math. Finance 1993) https://doi.org/10.1111/j.1467-9965.1993.tb00044.x"
    symbols = ["SPY", "EFA", "IEF", "VNQ", "DBC"]
    trade_symbols = []
    params = {}
    overlays = []
