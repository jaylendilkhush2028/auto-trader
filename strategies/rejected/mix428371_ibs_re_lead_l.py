"""Backlog idea #428371 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: evo232993_sp10_ibs_reversion_115959; g_lead_xrt_20_upro_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428371
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: evo232993_sp10_ibs_reversion_115959; g_lead_xrt_20_upro_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XRT", "UPRO", "IEF"]
    trade_symbols = ["TQQQ", "UPRO", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.216, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['XRT', 'UPRO', 'IEF'], 'params': {'leader': 'XRT', 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': False}
    overlays = []
