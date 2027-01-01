"""Backlog idea #374656 (sma_cross). Generated from research/backlog.jsonl.

sma_cross | slight adjustment: slow 200 -> 120; + chandelier exit.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374656
    family = "sma_cross"
    description = "sma_cross | slight adjustment: slow 200 -> 120; + chandelier exit."
    source = "Sprint 6 variation of tested idea lap_050ea373846f_sma_cross (rule: sma_cross)"
    symbols = ["QQQ", "SPY"]
    trade_symbols = ["QQQ"]
    params = {'fast': 25, 'slow': 120}
    overlays = ['atr_filter', 'vol_target', 'market_trend', 'chandelier']
