"""Backlog idea #431809 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: ix371149_trend_and_vol; ix372936_amihud_regime; g_tsmom_tqqq_63_0_m; ix378212_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431809
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: ix371149_trend_and_vol; ix372936_amihud_regime; g_tsmom_tqqq_63_0_m; ix378212_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "SHY", "GLD", "XLK", "IWM", "SMH", "TQQQ"]
    trade_symbols = ["SPY", "SHY", "GLD", "XLK", "SMH", "TQQQ"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'SHY', 'GLD', 'XLK'], 'params': {'on': 'SPY', 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'trend': 300, 'n': 20, 'long_n': 504}, 'overlays': ['breakeven'], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'SHY', 'n': 4, 'lookback': 252, 'q': 0.6, 'mode': 'avoid', 'trend': 50, 'freq': 'W'}, 'overlays': ['chandelier'], 'trade_symbols': ['SMH', 'SHY']}, {'family': 'tsmom', 'symbols': ['TQQQ'], 'params': {'n': 63, 'skip': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
