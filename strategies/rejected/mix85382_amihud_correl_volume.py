"""Backlog idea #85382 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp6_amihud_regime_67741; sp1_correlation_regime_29456; sp6_volume_reversal_69503.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 85382
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp6_amihud_regime_67741; sp1_correlation_regime_29456; sp6_volume_reversal_69503."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SPY", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "TLT", "DIA", "UPRO"]
    trade_symbols = ["TQQQ", "SSO", "TLT", "UPRO"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SPY', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 42, 'lookback': 252, 'q': 0.85, 'mode': 'rebound', 'trend': 50, 'freq': 'D', 'fast': 4}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'TLT', 'n': 10, 'lookback': 126, 'q': 0.75, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SSO', 'TLT']}, {'family': 'volume_reversal', 'symbols': ['DIA', 'UPRO', 'TLT'], 'params': {'gauge': 'DIA', 'risk_on': 'UPRO', 'risk_off': 'TLT', 'k': 5, 'vol_n': 200, 'hi': 1.3, 'lo': 0.7, 'move': 0.01, 'mode': 'filter', 'hold': 3, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}], 'risk_parity': True}
    overlays = []
