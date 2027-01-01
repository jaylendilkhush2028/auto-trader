"""Backlog idea #441726 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_lead_xlu_63_upro_shy; ix378212_ibs_reversion; ix371175_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 441726
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_lead_xlu_63_upro_shy; ix378212_ibs_reversion; ix371175_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLU", "UPRO", "SHY", "TQQQ", "DIA"]
    trade_symbols = ["UPRO", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XLU', 'UPRO', 'SHY'], 'params': {'leader': 'XLU', 'n': 63, 'risk_on': ['UPRO'], 'risk_off': ['SHY'], 'invert': True}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['DIA', 'TQQQ', 'SHY'], 'params': {'gauge': 'DIA', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 22, 'lookback': 315, 'q': 0.6, 'mode': 'rebound', 'trend': 100, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
