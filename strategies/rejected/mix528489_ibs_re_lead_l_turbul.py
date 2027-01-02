"""Backlog idea #528489 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp25_ibs_reversion_513976; g_lead_xrt_20_tqqq_shy; sp24_turbulence_regime_498255.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 528489
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp25_ibs_reversion_513976; g_lead_xrt_20_tqqq_shy; sp24_turbulence_regime_498255."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "XRT", "TQQQ", "SHY", "SPY", "EFA", "EEM", "TLT", "GLD", "DBC"]
    trade_symbols = ["QLD", "TQQQ", "SHY", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 22, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['XRT', 'TQQQ', 'SHY'], 'params': {'leader': 'XRT', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC', 'TQQQ'], 'params': {'members': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC'], 'lookback': 504, 'smooth': 21, 'rank_n': 504, 'off_q': 0.8, 'on_q': 0.8, 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'trend': 200, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
