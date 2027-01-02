"""Backlog idea #523245 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: auto490006_amihud_regime; sp24_turbulence_regime_498285; sp25_absorption_regime_517480.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 523245
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: auto490006_amihud_regime; sp24_turbulence_regime_498285; sp25_absorption_regime_517480."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SMH", "GLD", "TQQQ", "SPY", "TLT", "UPRO", "EFA", "EEM", "DBC", "XLP"]
    trade_symbols = ["TQQQ", "GLD", "UPRO", "TLT", "SMH", "XLP"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 34, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 10}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'TLT', 'GLD', 'UPRO'], 'params': {'members': ['SPY', 'TLT', 'GLD'], 'lookback': 252, 'smooth': 1, 'rank_n': 756, 'off_q': 0.8, 'on_q': 0.7, 'risk_on': 'UPRO', 'risk_off': 'TLT', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}, {'family': 'absorption_regime', 'symbols': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC', 'SMH', 'XLP'], 'params': {'members': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC'], 'n': 126, 'top': 1, 'fast': 5, 'slow': 252, 'enter': 0.5, 'exit': -1.0, 'risk_on': 'SMH', 'risk_off': 'XLP', 'trend': 100, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['SMH', 'XLP']}], 'risk_parity': True}
    overlays = []
