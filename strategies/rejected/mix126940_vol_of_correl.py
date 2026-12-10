"""Backlog idea #126940 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp9_vol_of_vol_regime_106649; auto57385_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 126940
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp9_vol_of_vol_regime_106649; auto57385_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TQQQ", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "GLD"]
    trade_symbols = ["TQQQ", "IEF", "UPRO", "GLD"]
    params = {'parts': [{'family': 'vol_of_vol_regime', 'symbols': ['QQQ', 'TQQQ', 'IEF'], 'params': {'gauge': 'QQQ', 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'vol_n': 10, 'vv_n': 21, 'kind': 'dlog', 'lookback': 252, 'q': 0.85, 'mode': 'rising', 'target': 1.25, 'trend': 50, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'IEF', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 12, 'lookback': 126, 'q': 0.8, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}], 'risk_parity': True}
    overlays = []
