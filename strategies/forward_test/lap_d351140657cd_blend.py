"""Backlog idea #29911 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: g_ibs_smh_0p1_0p8_5_0; g_lrs_qqq_150_spy_gld; evo9712_evo9604_evo9510_g_sbcorr_xlk_tlt_21_200; g_ratio_eem_spy_50_qqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 29911
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: g_ibs_smh_0p1_0p8_5_0; g_lrs_qqq_150_spy_gld; evo9712_evo9604_evo9510_g_sbcorr_xlk_tlt_21_200; g_ratio_eem_spy_50_qqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "QQQ", "SPY", "GLD", "XLK", "TLT", "EEM", "IEF"]
    trade_symbols = ["SMH", "SPY", "GLD", "XLK", "TLT", "QQQ", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['QQQ', 'SPY', 'GLD'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['SPY', 'GLD']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 5, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ratio_regime', 'symbols': ['EEM', 'SPY', 'QQQ', 'IEF'], 'params': {'num': 'EEM', 'den': 'SPY', 'n': 50, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
