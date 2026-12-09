"""Backlog idea #43541 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: evo9638_evo9467_evo9317_g_sbcorr_qqq_tlt_21_200; sp1_lead_lag_22740; sp1_ibs_reversion_18509; sp1_ratio_regime_22066 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43541
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: evo9638_evo9467_evo9317_g_sbcorr_qqq_tlt_21_200; sp1_lead_lag_22740; sp1_ibs_reversion_18509; sp1_ratio_regime_22066 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "LQD", "GLD", "IEF", "SMH", "XLK", "XLI", "XLU", "SPY"]
    trade_symbols = ["QQQ", "TLT", "SMH", "IEF", "XLK"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 15, 'trend': 300}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'GLD', 'IEF', 'SMH'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['SMH'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.2, 'exit': 0.7, 'max_hold': 2, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'GLD', 'TLT', 'XLK'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 250, 'risk_on': ['XLK'], 'risk_off': ['TLT']}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}], 'risk_parity': False}
    overlays = ['crash_vol']
