"""Backlog idea #38758 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: auto14178_ratio_regime; g_cross_smh_20_200.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38758
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: auto14178_ratio_regime; g_cross_smh_20_200."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SPY", "IEF", "UPRO", "SMH"]
    trade_symbols = ["UPRO", "IEF", "SMH"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['IWM', 'SPY', 'IEF', 'UPRO'], 'params': {'num': 'IWM', 'den': 'SPY', 'n': 118, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}, 'overlays': ['market_trend'], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'sma_cross', 'symbols': ['SMH'], 'params': {'fast': 20, 'slow': 200}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
