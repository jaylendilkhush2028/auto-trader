"""Backlog idea #440058 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: ix371183_correlation_regime; ix383549_amihud_regime; ix374763_inflation_surge_regime; ix371237_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 440058
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: ix371183_correlation_regime; ix383549_amihud_regime; ix374763_inflation_surge_regime; ix371237_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TQQQ", "IWM", "GLD", "TLT", "TIP", "IEF", "DBC", "QLD", "SHY", "HYG", "QQQ", "UPRO"]
    trade_symbols = ["TQQQ", "SPY", "TLT", "QLD", "SHY", "UPRO", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 8, 'lookback': 252, 'q': 0.875, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SPY', 'GLD', 'TLT'], 'params': {'gauge': 'IWM', 'risk_on': 'SPY', 'risk_off': 'TLT', 'n': 5, 'lookback': 504, 'q': 0.8, 'mode': 'rebound', 'trend': 0, 'freq': 'D', 'fast': 5}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'inflation_surge_regime', 'symbols': ['TIP', 'IEF', 'DBC', 'QLD', 'SHY'], 'params': {'gauge': 'both', 'growth': 'QLD', 'hedge': 'SHY', 'n': 42, 'signal': 'ret', 'thr': 0.006, 'lookback': 252, 'trend': 200, 'freq': 'W'}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'TLT', 'SPY', 'SHY', 'IEF', 'IWM', 'UPRO'], 'params': {'leader': 'HYG', 'n': 50, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': False}
    overlays = []
