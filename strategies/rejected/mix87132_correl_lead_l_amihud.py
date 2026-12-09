"""Backlog idea #87132 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix77728_correlation_regime; sp4_lead_lag_44006; sp5_amihud_regime_51134.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 87132
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix77728_correlation_regime; sp4_lead_lag_44006; sp5_amihud_regime_51134."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "QQQ", "TQQQ", "HYG", "SHY", "IEF", "TLT", "IWM", "UPRO"]
    trade_symbols = ["TQQQ", "TLT", "UPRO"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'QQQ', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 12, 'lookback': 302, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'IEF', 'TLT', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 21, 'lookback': 126, 'q': 0.8, 'mode': 'rebound', 'trend': 0, 'freq': 'D', 'fast': 2}, 'overlays': [], 'trade_symbols': ['UPRO']}], 'risk_parity': False}
    overlays = []
