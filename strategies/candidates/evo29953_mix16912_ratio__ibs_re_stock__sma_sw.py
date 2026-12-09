"""Backlog idea #29953 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: auto14244_ratio_regime; g_ibs_smh_0p1_0p7_5_0; evo9910_evo9801_evo9564_g_sbcorr_xlk_tlt_21_100; g_lrs_spy_100_xlk_gld | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 29953
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: auto14244_ratio_regime; g_ibs_smh_0p1_0p7_5_0; evo9910_evo9801_evo9564_g_sbcorr_xlk_tlt_21_100; g_lrs_spy_100_xlk_gld | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["EEM", "SPY", "QLD", "SHY", "XLK", "SMH", "TLT", "GLD"]
    trade_symbols = ["XLK", "SHY", "SMH", "TLT", "GLD"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['EEM', 'SPY', 'QLD', 'SHY', 'XLK'], 'params': {'num': 'EEM', 'den': 'SPY', 'n': 50, 'risk_on': ['XLK'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['XLK', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 5, 'trend': 150}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['SPY', 'XLK', 'GLD'], 'params': {'on': 'SPY', 'n': 100, 'risk_on': ['XLK'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['XLK', 'GLD']}], 'risk_parity': False}
    overlays = ['crash_vol']
