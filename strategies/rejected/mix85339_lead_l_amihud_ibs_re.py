"""Backlog idea #85339 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_22355; sp6_amihud_regime_67792; sp1_ibs_reversion_20056.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 85339
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_22355; sp6_amihud_regime_67792; sp1_ibs_reversion_20056."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "TLT", "SPY", "IEF", "TQQQ", "IWM", "SMH", "GLD", "QLD"]
    trade_symbols = ["TQQQ", "TLT", "QLD", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'QLD'], 'params': {'gauge': 'IWM', 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 42, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 5}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
