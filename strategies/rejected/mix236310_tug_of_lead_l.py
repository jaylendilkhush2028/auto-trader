"""Backlog idea #236310 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp11_tug_of_war_regime_133550; g_lead_lqd_20_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 236310
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp11_tug_of_war_regime_133550; g_lead_lqd_20_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "XLK", "LQD", "TQQQ", "SHY"]
    trade_symbols = ["XLK", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'tug_of_war_regime', 'symbols': ['IWM', 'XLK'], 'params': {'gauge': 'IWM', 'risk_on': 'XLK', 'risk_off': 'cash', 'n': 63, 'mode': 'smi', 'ma': 10, 'thr': 0.0, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['XLK']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
