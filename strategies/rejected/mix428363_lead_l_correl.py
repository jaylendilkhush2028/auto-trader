"""Backlog idea #428363 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix367629_lead_lag; sp14_correlation_regime_167538.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428363
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix367629_lead_lag; sp14_correlation_regime_167538."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "SSO", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "IEF", "UPRO", "SPY"]
    trade_symbols = ["SSO", "SHY", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['SMH', 'SSO', 'SHY'], 'params': {'leader': 'SMH', 'n': 63, 'risk_on': ['SSO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['atr_filter'], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF', 'UPRO', 'SPY', 'SMH'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 15, 'lookback': 529, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
