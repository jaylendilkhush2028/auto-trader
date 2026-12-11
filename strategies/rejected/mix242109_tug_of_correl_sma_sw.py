"""Backlog idea #242109 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp11_tug_of_war_regime_133582; sp5_correlation_regime_50218; sp12_sma_switch_143812.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 242109
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp11_tug_of_war_regime_133582; sp5_correlation_regime_50218; sp12_sma_switch_143812."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QLD", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "GLD", "TQQQ", "QQQ", "TLT"]
    trade_symbols = ["QLD", "SHY", "TQQQ", "GLD", "QQQ"]
    params = {'parts': [{'family': 'tug_of_war_regime', 'symbols': ['SPY', 'QLD', 'SHY'], 'params': {'gauge': 'SPY', 'risk_on': 'QLD', 'risk_off': 'SHY', 'n': 10, 'mode': 'smi', 'ma': 50, 'thr': 0.0, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 12, 'lookback': 88, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TLT', 'SPY', 'IEF', 'GLD'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
