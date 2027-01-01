"""Backlog idea #373041 (ratio_regime). Generated from research/backlog.jsonl.

ratio_regime | slight adjustment: + atr size exit.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 373041
    family = "ratio_regime"
    description = "ratio_regime | slight adjustment: + atr size exit."
    source = "Sprint 19 variation of tested idea lap_22ee026ebae0_ratio_regime (rule: ratio_regime)"
    symbols = ["XLI", "XLU", "QQQ", "IEF", "XLK", "QLD", "SHY", "SPY"]
    trade_symbols = ["QLD", "SHY"]
    params = {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['SHY']}
    overlays = ['kelly', 'scale_out', 'market_trend', 'crash_vol', 'atr_size']
