"""Backlog idea #47846 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: auto14014_ratio_regime; sp1_lead_lag_23490; auto14330_sma_switch.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47846
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: auto14014_ratio_regime; sp1_lead_lag_23490; auto14330_sma_switch."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "SPY", "IEF", "GLD", "UPRO", "HYG", "QQQ", "QLD", "TQQQ", "SHY"]
    trade_symbols = ["UPRO", "GLD", "QLD", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF', 'GLD', 'UPRO'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 38, 'risk_on': ['UPRO'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'QLD', 'GLD'], 'params': {'leader': 'HYG', 'n': 135, 'risk_on': ['QLD'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'sma_switch', 'symbols': ['SPY', 'TQQQ', 'SHY'], 'params': {'on': 'SPY', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
