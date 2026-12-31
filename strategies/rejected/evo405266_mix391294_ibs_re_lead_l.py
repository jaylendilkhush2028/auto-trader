"""Backlog idea #405266 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp19_ibs_reversion_221085; sp22_lead_lag_363515 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 405266
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp19_ibs_reversion_221085; sp22_lead_lag_363515 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "LQD", "QQQ", "IEF", "SHY", "GLD", "TLT", "SPY"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'IEF', 'SHY', 'GLD', 'TQQQ', 'TLT'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = ['crash_vol']
