"""Backlog idea #430001 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix371174_correlation_regime; ix372870_risk_appetite_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430001
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix371174_correlation_regime; ix372870_risk_appetite_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "SPY", "SHY", "IWM", "EEM", "EFA", "HYG", "LQD", "TLT", "GLD"]
    trade_symbols = ["QQQ", "SHY", "XLK"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'SPY', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'SHY', 'n': 15, 'lookback': 403, 'q': 0.99, 'trend': 150, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'risk_appetite_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EEM', 'EFA', 'HYG', 'LQD', 'IEF', 'TLT', 'SHY', 'GLD', 'XLK'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EEM', 'EFA', 'HYG', 'LQD', 'IEF', 'TLT', 'SHY', 'GLD'], 'risk_on': 'XLK', 'risk_off': 'SHY', 'ret_n': 10, 'vol_n': 21, 'smooth': 10, 'mode': 'level', 'thr': -0.1, 'lookback': 252, 'q': 0.1, 'trend': 200, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'SHY']}], 'risk_parity': False}
    overlays = []
