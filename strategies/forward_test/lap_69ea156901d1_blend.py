"""Backlog idea #16727 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: evo9942_evo9734_g_ibs_smh_0p1_0p7_10_0; g_ratio_smh_spy_100_xlk_shy; g_sbcorr_xlk_tlt_42_100; g_breadth_countries_100_60_xlk_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 16727
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: evo9942_evo9734_g_ibs_smh_0p1_0p7_10_0; g_ratio_smh_spy_100_xlk_shy; g_sbcorr_xlk_tlt_42_100; g_breadth_countries_100_60_xlk_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "SPY", "XLK", "SHY", "TLT", "EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI", "IEF"]
    trade_symbols = ["SMH", "XLK", "SHY", "TLT", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.075, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'XLK', 'SHY'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 100, 'risk_on': ['XLK'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['XLK', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 42, 'trend': 100}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI', 'XLK', 'IEF'], 'params': {'members': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI'], 'n': 100, 'threshold': 0.6, 'risk_on': ['XLK'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['XLK', 'IEF']}], 'risk_parity': True}
    overlays = []
