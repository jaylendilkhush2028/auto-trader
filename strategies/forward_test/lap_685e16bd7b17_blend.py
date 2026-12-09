"""Backlog idea #38552 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: auto13785_breadth_regime; g_sbcorr_xlk_tlt_42_100; evo9951_evo9749_g_ibs_smh_0p1_0p7_5_0; evo9728_g_lead_hyg_40_qqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38552
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: auto13785_breadth_regime; g_sbcorr_xlk_tlt_42_100; evo9951_evo9749_g_ibs_smh_0p1_0p7_5_0; evo9728_g_lead_hyg_40_qqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "QQQ", "IEF", "SPY", "GLD", "XLK", "TLT", "HYG", "SHY"]
    trade_symbols = ["QQQ", "GLD", "XLK", "TLT", "SMH", "SHY"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'QQQ', 'IEF', 'SPY', 'GLD'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.4, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 42, 'trend': 100}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.075, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
