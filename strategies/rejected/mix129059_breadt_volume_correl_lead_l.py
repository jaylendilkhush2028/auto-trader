"""Backlog idea #129059 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp8_breadth_regime_89970; sp6_volume_reversal_69222; sp2_correlation_regime_34634; sp1_lead_lag_23963.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 129059
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp8_breadth_regime_89970; sp6_volume_reversal_69222; sp2_correlation_regime_34634; sp1_lead_lag_23963."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "XLK", "DIA", "TQQQ", "SSO", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "HYG"]
    trade_symbols = ["TQQQ", "GLD", "SSO", "TLT", "IEF"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'XLK', 'DIA', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 100, 'threshold': 0.4, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'volume_reversal', 'symbols': ['QQQ', 'SSO', 'TLT'], 'params': {'gauge': 'QQQ', 'risk_on': 'SSO', 'risk_off': 'TLT', 'k': 1, 'vol_n': 20, 'hi': 1.2, 'lo': 0.8, 'move': 0.005, 'mode': 'filter', 'hold': 3, 'trend': 50, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SSO', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'DIA', 'IWM', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 126, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 75, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
