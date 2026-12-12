"""Backlog idea #325342 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp18_drawdown_control_214271; sp18_protective_aa_214259; g_ratio_xhb_spy_50_qld_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325342
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp18_drawdown_control_214271; sp18_protective_aa_214259; g_ratio_xhb_spy_50_qld_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SHY", "SPY", "XHB", "QLD"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SHY", "QLD"]
    params = {'parts': [{'family': 'drawdown_control', 'symbols': ['QQQ'], 'params': {'max_dd': 0.06, 'reentry': 30}, 'overlays': [], 'trade_symbols': None}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'SHY', 'SPY'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['SHY'], 'top_k': 4, 'protection': 0, 'n': 474}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'QLD', 'IEF'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': True}
    overlays = []
