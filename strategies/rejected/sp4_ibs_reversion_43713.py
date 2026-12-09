"""Backlog idea #44547 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 4 (mean_reversion) variation: XLK -> UPRO; UPRO -> TQQQ; add overlay crash_vol.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 44547
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 4 (mean_reversion) variation: XLK -> UPRO; UPRO -> TQQQ; add overlay crash_vol."
    source = "Sprint 1 variation of tested idea lap_5799718cab33_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ", "SPY"]
    trade_symbols = ["TQQQ"]
    params = {'entry': 0.15, 'exit': 0.875, 'max_hold': 8, 'trend': 0}
    overlays = ['crash_vol']
