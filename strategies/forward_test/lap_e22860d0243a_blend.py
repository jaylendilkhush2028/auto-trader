"""Backlog idea #29927 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_sbcorr_xlk_tlt_21_200; evo9951_evo9749_g_ibs_smh_0p1_0p7_5_0; evo9385_g_trendvol_spy_100_20_spy_gld.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 29927
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_sbcorr_xlk_tlt_21_200; evo9951_evo9749_g_ibs_smh_0p1_0p7_5_0; evo9385_g_trendvol_spy_100_20_spy_gld."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "SMH", "SPY", "GLD"]
    trade_symbols = ["XLK", "TLT", "SMH", "SPY", "GLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 21, 'trend': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.075, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'GLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 20, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': ['market_trend'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
