"""Backlog idea #181563 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_23077; auto57574_correlation_regime; sp6_amihud_regime_68573; sp9_trend_and_vol_104783.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 181563
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_23077; auto57574_correlation_regime; sp6_amihud_regime_68573; sp9_trend_and_vol_104783."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "GLD", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "TLT", "DIA", "SHY", "QLD"]
    trade_symbols = ["TQQQ", "IEF", "TLT", "SPY", "QQQ", "GLD", "QLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'UPRO', 'GLD', 'TQQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 15, 'lookback': 252, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'amihud_regime', 'symbols': ['SPY', 'DIA', 'SHY', 'TQQQ', 'TLT'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 21, 'lookback': 126, 'q': 0.99, 'mode': 'rebound', 'trend': 0, 'freq': 'W', 'fast': 1}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD', 'QLD'], 'params': {'on': 'SPY', 'trend': 320, 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['atr_filter'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
