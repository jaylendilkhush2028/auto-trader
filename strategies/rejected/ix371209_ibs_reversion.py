"""Backlog idea #371209 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: max_hold 4 -> 3; + vol target exit.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371209
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: max_hold 4 -> 3; + vol target exit."
    source = "Sprint 10 variation of tested idea lap_e1ee361691d2_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ", "SPY"]
    trade_symbols = ["TQQQ"]
    params = {'entry': 0.15, 'exit': 0.7, 'max_hold': 3, 'trend': 0}
    overlays = ['market_trend', 'vol_target']
