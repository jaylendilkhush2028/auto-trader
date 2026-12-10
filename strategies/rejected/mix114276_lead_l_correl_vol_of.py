"""Backlog idea #114276 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: auto13813_lead_lag; sp8_correlation_regime_90486; sp9_vol_of_vol_regime_106675.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 114276
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: auto13813_lead_lag; sp8_correlation_regime_90486; sp9_vol_of_vol_regime_106675."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "TQQQ", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "GLD", "TLT", "UPRO", "DIA", "QQQ"]
    trade_symbols = ["TQQQ", "IEF", "TLT", "QQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF'], 'params': {'leader': 'LQD', 'n': 79, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'TLT', 'TQQQ', 'UPRO', 'DIA'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 15, 'lookback': 176, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'vol_of_vol_regime', 'symbols': ['QQQ', 'TLT'], 'params': {'gauge': 'QQQ', 'risk_on': 'QQQ', 'risk_off': 'TLT', 'vol_n': 5, 'vv_n': 42, 'kind': 'cv', 'lookback': 756, 'q': 0.9, 'mode': 'rising', 'target': 1.5, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
