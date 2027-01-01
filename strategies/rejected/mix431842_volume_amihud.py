"""Backlog idea #431842 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix374796_volume_reversal; ix374716_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431842
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix374796_volume_reversal; ix374716_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SSO", "GLD", "QQQ", "TQQQ", "TLT", "SHY"]
    trade_symbols = ["SSO", "GLD", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['IWM', 'SSO', 'GLD'], 'params': {'gauge': 'IWM', 'risk_on': 'SSO', 'risk_off': 'GLD', 'k': 1, 'vol_n': 20, 'hi': 2.0, 'lo': 0.8, 'move': 0.0, 'mode': 'filter', 'hold': 1, 'trend': 50, 'freq': 'D'}, 'overlays': ['atr_filter'], 'trade_symbols': ['SSO', 'GLD']}, {'family': 'amihud_regime', 'symbols': ['QQQ', 'TQQQ', 'TLT', 'SHY'], 'params': {'gauge': 'QQQ', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 8, 'lookback': 756, 'q': 0.95, 'mode': 'rebound', 'trend': 250, 'freq': 'W', 'fast': 2}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
