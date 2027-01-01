"""Backlog idea #371185 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: + vol target exit.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371185
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: + vol target exit."
    source = "Sprint 1 variation of tested idea lap_8eabf9c65775_ibs_reversion (rule: ibs_reversion)"
    symbols = ["XLK", "SPY"]
    trade_symbols = ["XLK"]
    params = {'entry': 0.225, 'exit': 0.7, 'max_hold': 20, 'trend': 0}
    overlays = ['market_trend', 'vol_target']
