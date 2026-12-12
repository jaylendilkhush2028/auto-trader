"""Backlog idea #325453 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp18_trend_and_vol_214408; g_breadth_style_200_50_qld_ief; sp18_protective_aa_214259; auto57239_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325453
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp18_trend_and_vol_214408; g_breadth_style_200_50_qld_ief; sp18_protective_aa_214259; auto57239_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "GLD", "TQQQ", "SHY", "IWD", "IWF", "IWN", "IWO", "MDY", "QLD", "IEF", "XLK", "SMH", "XLY", "XLV", "IWM", "XLF", "XLE", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["SPY", "QQQ", "GLD", "TQQQ", "SHY", "QLD", "IEF", "XLK", "SMH", "XLY", "XLV", "IWM"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD', 'TQQQ', 'SHY'], 'params': {'on': 'SPY', 'trend': 140, 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': ['atr_filter'], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'QLD', 'IEF'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'SHY', 'SPY'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['SHY'], 'top_k': 4, 'protection': 0, 'n': 474}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 12, 'lookback': 88, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
