"""Backlog idea #325483 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_lead_xlu_20_qld_ief; sp15_amihud_regime_178691.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325483
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_lead_xlu_20_qld_ief; sp15_amihud_regime_178691."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLU", "QLD", "IEF", "SPY", "IWM", "TQQQ"]
    trade_symbols = ["QLD", "IEF", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XLU', 'QLD', 'IEF'], 'params': {'leader': 'XLU', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': True}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'amihud_regime', 'symbols': ['SPY', 'IWM', 'TQQQ'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 29, 'lookback': 252, 'q': 0.8, 'mode': 'rebound', 'trend': 30, 'freq': 'W', 'fast': 3}, 'overlays': [], 'trade_symbols': ['TQQQ']}], 'risk_parity': False}
    overlays = []
