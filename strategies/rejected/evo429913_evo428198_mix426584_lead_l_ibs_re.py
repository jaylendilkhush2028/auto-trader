"""Backlog idea #429913 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix362218_lead_lag; sp16_ibs_reversion_188374 | mutation: add overlay (only while SPY is above its 200-day) | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 429913
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix362218_lead_lag; sp16_ibs_reversion_188374 | mutation: add overlay (only while SPY is above its 200-day) | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "IEF", "GLD", "TQQQ", "SPY"]
    trade_symbols = ["QQQ", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'IEF', 'GLD'], 'params': {'leader': 'LQD', 'n': 806, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['market_trend', 'crash_vol']
