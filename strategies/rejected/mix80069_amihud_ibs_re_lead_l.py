"""Backlog idea #80069 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: auto57530_amihud_regime; ix58804_ibs_reversion; auto53554_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 80069
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: auto57530_amihud_regime; ix58804_ibs_reversion; auto53554_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DIA", "TQQQ", "SHY", "TLT", "LQD", "IEF", "QLD"]
    trade_symbols = ["TQQQ", "TLT", "QLD", "IEF"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['DIA', 'TQQQ', 'SHY', 'TLT'], 'params': {'gauge': 'DIA', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 42, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 100, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.8, 'max_hold': 15, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF', 'QLD'], 'params': {'leader': 'LQD', 'n': 94, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': False}
    overlays = []
