"""Backlog idea #112399 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_ratio_xrt_xlp_200_qld_shy; sp1_ibs_reversion_19255; sp4_lead_lag_44006.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 112399
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_ratio_xrt_xlp_200_qld_shy; sp1_ibs_reversion_19255; sp4_lead_lag_44006."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XRT", "XLP", "QLD", "SHY", "TQQQ", "HYG", "QQQ", "SPY", "IEF", "TLT"]
    trade_symbols = ["QLD", "SHY", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XRT', 'XLP', 'QLD', 'SHY'], 'params': {'num': 'XRT', 'den': 'XLP', 'n': 200, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'IEF', 'TLT', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
