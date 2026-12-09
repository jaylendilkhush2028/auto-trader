"""Backlog idea #45729 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_markov_chain_25100; g_lead_xrt_20_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45729
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_markov_chain_25100; g_lead_xrt_20_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XRT", "TQQQ", "IEF"]
    trade_symbols = ["SMH", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'markov_chain', 'symbols': ['SMH'], 'params': {'thr': 0.352}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['XRT', 'TQQQ', 'IEF'], 'params': {'leader': 'XRT', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
