"""Backlog idea #430043 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix371101_trend_and_vol; ix371190_correlation_regime; ix371203_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430043
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix371101_trend_and_vol; ix371190_correlation_regime; ix371203_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "GLD", "QLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "LQD", "TLT", "SHY", "SMH"]
    trade_symbols = ["SPY", "QQQ", "GLD", "QLD", "SMH", "TLT"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD', 'QLD'], 'params': {'on': 'SPY', 'trend': 175, 'n': 32, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['atr_filter', 'crash_vol'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'UPRO', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'cash', 'n': 10, 'lookback': 202, 'q': 0.99, 'trend': 105, 'freq': 'W'}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'SPY', 'XLK', 'SMH'], 'params': {'leader': 'LQD', 'n': 64, 'risk_on': ['SMH'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'TLT']}], 'risk_parity': True}
    overlays = []
