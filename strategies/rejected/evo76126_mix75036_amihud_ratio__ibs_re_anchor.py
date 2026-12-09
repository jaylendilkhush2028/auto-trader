"""Backlog idea #76126 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp6_amihud_regime_67302; g_ratio_xli_xlu_50_qld_shy; sp1_ibs_reversion_20301; sp2_anchor_52w_37974 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 76126
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp6_amihud_regime_67302; g_ratio_xli_xlu_50_qld_shy; sp1_ibs_reversion_20301; sp2_anchor_52w_37974 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SMH", "GLD", "XLI", "XLU", "QLD", "SHY", "TQQQ", "TLT", "SPY"]
    trade_symbols = ["SMH", "GLD", "QLD", "SHY", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'GLD', 'n': 84, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 8}, 'overlays': ['atr_filter'], 'trade_symbols': ['SMH', 'GLD']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QLD', 'SHY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'anchor_52w', 'symbols': ['IWM', 'TQQQ', 'TLT'], 'params': {'anchor': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'window': 252, 'hist': 1260, 'beta': 0.75, 'mode': 'rank', 'freq': 'D', 'lookback': 504, 'q': 0.4}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = ['crash_vol']
