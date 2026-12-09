"""Backlog idea #76231 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix58809_amihud_regime; sp1_lead_lag_22160; auto53372_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 76231
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix58809_amihud_regime; sp1_lead_lag_22160; auto53372_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "UPRO", "TLT", "HYG", "QQQ", "IEF", "SPY", "GLD", "TQQQ"]
    trade_symbols = ["UPRO", "TLT", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'TLT'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'TLT', 'n': 21, 'lookback': 252, 'q': 0.85, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 5}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'TLT']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'UPRO'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['UPRO'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 7, 'trend': 0}, 'overlays': ['kelly'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
