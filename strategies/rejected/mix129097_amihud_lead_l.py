"""Backlog idea #129097 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp6_amihud_regime_68203; g_lead_lqd_20_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 129097
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp6_amihud_regime_68203; g_lead_lqd_20_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DIA", "TQQQ", "SHY", "LQD", "IEF"]
    trade_symbols = ["TQQQ", "SHY", "IEF"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['DIA', 'TQQQ', 'SHY'], 'params': {'gauge': 'DIA', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 25, 'lookback': 252, 'q': 0.99, 'mode': 'rebound', 'trend': 100, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
