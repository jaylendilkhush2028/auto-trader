"""Backlog idea #441630 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix371121_lead_lag; ix378212_ibs_reversion; ix383555_amihud_regime | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 441630
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix371121_lead_lag; ix378212_ibs_reversion; ix383555_amihud_regime | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "TLT", "SHY", "TQQQ", "IWM", "SMH", "GLD", "SPY"]
    trade_symbols = ["TQQQ", "SHY", "QQQ", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['atr_filter'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'QQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'QQQ', 'risk_off': 'GLD', 'n': 42, 'lookback': 151, 'q': 0.48, 'mode': 'rebound', 'trend': 250, 'freq': 'W', 'fast': 5}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': False}
    overlays = ['crash_vol']
