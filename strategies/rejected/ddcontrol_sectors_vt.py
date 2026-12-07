"""Backlog idea #658 (drawdown_control). Generated from research/backlog.jsonl.

Hold, but step out after a 10% drawdown from the 1-year high until price retakes the 50-day (positions sized to 10% target volatility) on the 9 SPDR sectors.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 658
    family = "drawdown_control"
    description = "Hold, but step out after a 10% drawdown from the 1-year high until price retakes the 50-day (positions sized to 10% target volatility) on the 9 SPDR sectors."
    source = "Grossman & Zhou, 'Optimal investment strategies for controlling drawdowns' (Math. Finance 1993) https://doi.org/10.1111/j.1467-9965.1993.tb00044.x"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
