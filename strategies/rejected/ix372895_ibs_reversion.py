"""Backlog idea #372895 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: market IWM -> SMH; entry 0.25 -> 0.4.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372895
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: market IWM -> SMH; entry 0.25 -> 0.4."
    source = "Sprint 22 variation of tested idea lap_03cab4185965_ibs_reversion (rule: ibs_reversion)"
    symbols = ["SMH"]
    trade_symbols = []
    params = {'entry': 0.4, 'exit': 0.8, 'max_hold': 5, 'trend': 0}
    overlays = ['market_trend', 'vol_target']
