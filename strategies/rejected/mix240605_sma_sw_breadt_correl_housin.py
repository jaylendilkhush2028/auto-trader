"""Backlog idea #240605 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp12_sma_switch_143048; g_breadth_style_200_50_tqqq_ief; auto57239_correlation_regime; sp20_housing_lead_regime_238706.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 240605
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp12_sma_switch_143048; g_breadth_style_200_50_tqqq_ief; auto57239_correlation_regime; sp20_housing_lead_regime_238706."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TQQQ", "SHY", "TLT", "GLD", "IWD", "IWF", "IWN", "IWO", "MDY", "SPY", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "XHB"]
    trade_symbols = ["QQQ", "GLD", "TQQQ", "IEF", "TLT"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'SHY', 'TLT', 'GLD'], 'params': {'on': 'QQQ', 'n': 198, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'breadth_regime', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'TQQQ', 'IEF'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 12, 'lookback': 88, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'housing_lead_regime', 'symbols': ['SPY', 'XHB', 'QQQ', 'TLT'], 'params': {'signal': 'XHB', 'base': 'SPY', 'mode': 'ma', 'n': 63, 'thr': -0.01, 'confirm': 1, 'risk_on': 'QQQ', 'risk_off': 'TLT', 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
