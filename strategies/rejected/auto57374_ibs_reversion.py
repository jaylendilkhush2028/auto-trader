"""Backlog idea #57374 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | variation: XLK -> TQQQ; drop overlay crash_vol.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57374
    family = "ibs_reversion"
    description = "ibs_reversion | variation: XLK -> TQQQ; drop overlay crash_vol."
    source = "Sprint 1 variation of tested idea lap_f43cc9df0a14_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.12}
    overlays = ['market_trend']
