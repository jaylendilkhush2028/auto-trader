"""Backlog idea #430138 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_ratio_xly_xlp_50_tqqq_shy; g_lead_xlu_63_tqqq_ief; ix371130_cycle_state_momentum.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430138
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_ratio_xly_xlp_50_tqqq_shy; g_lead_xlu_63_tqqq_ief; ix371130_cycle_state_momentum."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLY", "XLP", "TQQQ", "SHY", "XLU", "IEF", "SPY", "SMH"]
    trade_symbols = ["TQQQ", "SHY", "IEF", "SMH"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'TQQQ', 'SHY'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['XLU', 'TQQQ', 'IEF'], 'params': {'leader': 'XLU', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': True}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'cycle_state_momentum', 'symbols': ['SPY', 'SMH', 'SHY'], 'params': {'gauge': 'SPY', 'risk_on': 'SMH', 'risk_off': 'SHY', 'slow': 378, 'fast': 21, 'mode': 'learned', 'correction': 0.75, 'rebound': 0.25, 'bear': 0.2, 'window': 1260, 'min_obs': 40, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH', 'SHY']}], 'risk_parity': True}
    overlays = []
