"""Backlog idea #374639 (tsmom). Generated from research/backlog.jsonl.

tsmom | slight adjustment: + scale out exit.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374639
    family = "tsmom"
    description = "tsmom | slight adjustment: + scale out exit."
    source = "Sprint 21 variation of tested idea lap_8b3185f742fa_tsmom (rule: tsmom)"
    symbols = ["QQQ", "SPY"]
    trade_symbols = ["QQQ"]
    params = {'n': 126, 'skip': 0, 'freq': 'W'}
    overlays = ['breakeven', 'market_trend', 'crash_vol', 'vol_target', 'scale_out']
