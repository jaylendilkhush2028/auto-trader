"""Backlog idea #431768 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_ratio_xly_xlp_200_upro_ief; ix371168_macro_momentum_regime; ix378215_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431768
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_ratio_xly_xlp_200_upro_ief; ix371168_macro_momentum_regime; ix378215_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLY", "XLP", "UPRO", "IEF", "DBC", "HYG", "TIP", "SPY", "SMH", "SHY", "QLD"]
    trade_symbols = ["UPRO", "IEF", "SMH", "SHY", "QLD"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'UPRO', 'IEF'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 200, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'macro_momentum_regime', 'symbols': ['DBC', 'IEF', 'HYG', 'TIP', 'SPY', 'SMH', 'SHY'], 'params': {'gauges': ['commodities', 'rates', 'credit', 'inflation', 'sentiment'], 'risk_on': 'SMH', 'risk_off': 'SHY', 'n': 21, 'thr': 0.24, 'mode': 'switch', 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.16, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': ['time_exit', 'kelly'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
