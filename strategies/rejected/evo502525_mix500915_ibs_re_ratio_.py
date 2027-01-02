"""Backlog idea #502525 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: auto490096_ibs_reversion; g_ratio_smh_spy_200_tqqq_ief | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 502525
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: auto490096_ibs_reversion; g_ratio_smh_spy_200_tqqq_ief | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SMH", "SPY", "IEF"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 7, 'trend': 0}, 'overlays': ['chandelier'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'TQQQ', 'IEF'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = ['market_trend']
