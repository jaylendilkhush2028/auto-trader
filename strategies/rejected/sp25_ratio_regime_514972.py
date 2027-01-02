"""Backlog idea #516716 (ratio_regime). Generated from research/backlog.jsonl.

ratio_regime | sprint 25 (pairs_stat_arb) variation: QQQ -> XLK; XLK -> TQQQ.
Why it might work: a nearby setting of a pairs stat arb rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 516716
    family = "ratio_regime"
    description = "ratio_regime | sprint 25 (pairs_stat_arb) variation: QQQ -> XLK; XLK -> TQQQ."
    source = "Sprint 25 variation of tested idea lap_df07a91fc1b1_ratio_regime (rule: ratio_regime)"
    symbols = ["XLI", "XLU", "QQQ", "SHY", "XLK", "TQQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}
    overlays = ['market_trend']
