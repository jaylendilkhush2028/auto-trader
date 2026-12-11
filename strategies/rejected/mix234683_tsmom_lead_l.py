"""Backlog idea #234683 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_tsmom_tqqq_63_0_m; g_lead_xrt_20_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 234683
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_tsmom_tqqq_63_0_m; g_lead_xrt_20_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XRT", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'tsmom', 'symbols': ['TQQQ'], 'params': {'n': 63, 'skip': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['XRT', 'TQQQ', 'SHY'], 'params': {'leader': 'XRT', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
