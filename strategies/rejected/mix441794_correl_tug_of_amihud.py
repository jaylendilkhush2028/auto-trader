"""Backlog idea #441794 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp23_correlation_regime_432048; ix380092_tug_of_war_regime; ix371104_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 441794
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp23_correlation_regime_432048; ix380092_tug_of_war_regime; ix371104_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TLT", "IEF", "SHY", "UPRO", "DIA", "QQQ", "TQQQ", "IWM", "SMH", "GLD"]
    trade_symbols = ["UPRO", "IEF", "TQQQ", "TLT", "GLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'TLT', 'IEF', 'SHY', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 10, 'lookback': 126, 'q': 0.75, 'trend': 160, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'tug_of_war_regime', 'symbols': ['DIA', 'QQQ', 'TLT', 'TQQQ'], 'params': {'gauge': 'DIA', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 4, 'mode': 'divergence', 'ma': 200, 'thr': 0.02, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 42, 'lookback': 76, 'q': 0.6, 'mode': 'rebound', 'trend': 250, 'freq': 'W', 'fast': 5}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
