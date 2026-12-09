"""Backlog idea #102379 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp8_cycle_state_momentum_93304; sp1_lead_lag_22497.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 102379
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp8_cycle_state_momentum_93304; sp1_lead_lag_22497."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "TQQQ", "SHY", "LQD", "QQQ", "TLT"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'cycle_state_momentum', 'symbols': ['SPY', 'TQQQ', 'SHY'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'slow': 378, 'fast': 10, 'mode': 'learned', 'correction': 0.75, 'rebound': 1.0, 'bear': 0.0, 'window': 1260, 'min_obs': 120, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 88, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
