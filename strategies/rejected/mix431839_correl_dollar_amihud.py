"""Backlog idea #431839 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix376435_correlation_regime; ix374626_dollar_cycle_regime; ix371175_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431839
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix376435_correlation_regime; ix374626_dollar_cycle_regime; ix371175_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "QLD", "UUP", "GLD", "DIA", "TQQQ", "SHY"]
    trade_symbols = ["QLD", "QQQ", "GLD", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'cash', 'n': 15, 'lookback': 403, 'q': 0.7, 'trend': 150, 'freq': 'D'}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD']}, {'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'QQQ', 'GLD'], 'params': {'dollar': 'UUP', 'risk_on': 'QQQ', 'risk_off': 'GLD', 'n': 315, 'signal': 'pct', 'thr': 0.0, 'ma': 100, 'lookback': 756, 'scale': False, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'amihud_regime', 'symbols': ['DIA', 'TQQQ', 'SHY'], 'params': {'gauge': 'DIA', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 22, 'lookback': 315, 'q': 0.6, 'mode': 'rebound', 'trend': 100, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
