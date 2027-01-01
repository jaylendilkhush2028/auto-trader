"""Backlog idea #371205 (ratio_regime). Generated from research/backlog.jsonl.

ratio_regime | slight adjustment: + breakeven exit.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371205
    family = "ratio_regime"
    description = "ratio_regime | slight adjustment: + breakeven exit."
    source = "Sprint 7 variation of tested idea lap_df07a91fc1b1_ratio_regime (rule: ratio_regime)"
    symbols = ["XLI", "XLU", "QQQ", "SHY", "UPRO"]
    trade_symbols = ["UPRO", "SHY"]
    params = {'num': 'XLI', 'den': 'XLU', 'n': 62, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}
    overlays = ['market_trend', 'vol_target', 'breakeven']
