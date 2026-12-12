"""Backlog idea #325461 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp18_sma_switch_213911; g_breadth_style_200_50_tqqq_shy; sp18_protective_aa_214373.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325461
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp18_sma_switch_213911; g_breadth_style_200_50_tqqq_shy; sp18_protective_aa_214373."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "QLD", "GLD", "IWD", "IWF", "IWN", "IWO", "MDY", "SPY", "TQQQ", "SHY", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF"]
    trade_symbols = ["QLD", "GLD", "TQQQ", "SHY", "QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'QLD', 'GLD'], 'params': {'on': 'QQQ', 'n': 201, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'breadth_regime', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'TQQQ', 'SHY'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'GLD', 'SPY'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['IEF'], 'top_k': 4, 'protection': 0, 'n': 88}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF']}], 'risk_parity': True}
    overlays = []
