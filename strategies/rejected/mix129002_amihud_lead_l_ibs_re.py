"""Backlog idea #129002 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp6_amihud_regime_67741; g_lead_xrt_20_tqqq_shy; sp1_ibs_reversion_18936.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 129002
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp6_amihud_regime_67741; g_lead_xrt_20_tqqq_shy; sp1_ibs_reversion_18936."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SPY", "TQQQ", "XRT", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SPY', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 42, 'lookback': 252, 'q': 0.85, 'mode': 'rebound', 'trend': 50, 'freq': 'D', 'fast': 4}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'lead_lag', 'symbols': ['XRT', 'TQQQ', 'SHY'], 'params': {'leader': 'XRT', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
