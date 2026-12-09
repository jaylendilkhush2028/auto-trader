"""Backlog idea #78278 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_24077; auto57629_amihud_regime; sp5_correlation_regime_50139.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 78278
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_24077; auto57629_amihud_regime; sp5_correlation_regime_50139."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "SHY", "SPY", "GLD", "TQQQ", "IEF", "TLT", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["TQQQ", "GLD", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'SPY', 'GLD', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'amihud_regime', 'symbols': ['SPY', 'TQQQ', 'IEF', 'TLT'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 5, 'lookback': 504, 'q': 0.7, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 5}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 15, 'lookback': 197, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
