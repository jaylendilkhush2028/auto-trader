"""Backlog idea #434655 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp10_ibs_reversion_115959; ix376473_dollar_cycle_regime; g_breadth_industries_200_50_qld_ief; ix374640_stock_bond_corr_regime | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 434655
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp10_ibs_reversion_115959; ix376473_dollar_cycle_regime; g_breadth_industries_200_50_qld_ief; ix374640_stock_bond_corr_regime | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "UUP", "UPRO", "SPY", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "QLD", "IEF", "QQQ", "TLT", "SSO", "XLK"]
    trade_symbols = ["TQQQ", "UPRO", "SPY", "QLD", "IEF", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'UPRO', 'SPY'], 'params': {'dollar': 'UUP', 'risk_on': 'UPRO', 'risk_off': 'SPY', 'n': 189, 'signal': 'ret', 'thr': 0.02, 'ma': 50, 'lookback': 302, 'scale': False, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'SPY']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'QLD', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO', 'SMH', 'XLK', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 16, 'trend': 125}, 'overlays': ['crash_vol', 'scale_out'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = ['market_trend']
