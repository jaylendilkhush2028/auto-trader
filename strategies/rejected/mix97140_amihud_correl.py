"""Backlog idea #97140 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: auto57291_amihud_regime; sp1_correlation_regime_27756.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 97140
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: auto57291_amihud_regime; sp1_correlation_regime_27756."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "TQQQ", "SHY", "SPY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'TQQQ', 'SHY', 'SPY'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 17, 'lookback': 126, 'q': 0.95, 'mode': 'avoid', 'trend': 0, 'freq': 'W', 'fast': 6}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 10, 'lookback': 126, 'q': 0.9, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
