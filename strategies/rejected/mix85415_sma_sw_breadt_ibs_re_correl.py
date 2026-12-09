"""Backlog idea #85415 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp6_sma_switch_62651; sp2_breadth_regime_34073; auto57370_ibs_reversion; sp2_correlation_regime_34693.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 85415
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp6_sma_switch_62651; sp2_breadth_regime_34073; auto57370_ibs_reversion; sp2_correlation_regime_34693."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "SHY", "QLD", "SPY", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "XLK", "TQQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["QLD", "SHY", "TQQQ", "IEF", "GLD"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'SHY', 'QLD'], 'params': {'on': 'QQQ', 'n': 188, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'XLK', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 100, 'threshold': 0.4, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.131, 'exit': 0.99, 'max_hold': 6, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF', 'SPY', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 15, 'lookback': 126, 'q': 0.85, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
