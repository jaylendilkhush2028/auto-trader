"""Backlog idea #325370 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp16_ibs_reversion_188374; g_breadth_industries_200_50_tqqq_ief; sp18_trend_and_vol_214336; sp18_protective_aa_214295.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325370
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp16_ibs_reversion_188374; g_breadth_industries_200_50_tqqq_ief; sp18_trend_and_vol_214336; sp18_protective_aa_214295."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "IEF", "SPY", "QQQ", "GLD", "XLK", "XLY", "XLV", "IWM", "SHY"]
    trade_symbols = ["TQQQ", "IEF", "SPY", "QQQ", "GLD", "XLK", "SMH", "XLY", "XLV", "IWM", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'trend': 400, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['atr_filter', 'market_trend'], 'trade_symbols': None}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'SHY'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['SHY'], 'top_k': 1, 'protection': 0, 'n': 158}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
