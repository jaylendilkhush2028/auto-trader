"""Backlog idea #161209 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp6_amihud_regime_66942; auto53602_lead_lag; sp1_ibs_reversion_21058 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 161209
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp6_amihud_regime_66942; auto53602_lead_lag; sp1_ibs_reversion_21058 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "TQQQ", "SHY", "HYG", "IEF", "GLD"]
    trade_symbols = ["TQQQ", "SHY", "GLD"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['SPY', 'TQQQ', 'SHY'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 44, 'lookback': 252, 'q': 0.3, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 4}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'IEF', 'SHY', 'GLD'], 'params': {'leader': 'HYG', 'n': 14, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['crash_vol']
