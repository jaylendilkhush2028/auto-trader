"""Backlog idea #38737 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: c5_vrp_switch_qqq_ief_qqq_ief; evo13437_g_ratio_xli_xlu_50_tqqq_ief; sp1_lead_lag_22426; ix31467_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38737
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: c5_vrp_switch_qqq_ief_qqq_ief; evo13437_g_ratio_xli_xlu_50_tqqq_ief; sp1_lead_lag_22426; ix31467_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["^VIX", "SPY", "QQQ", "IEF", "XLI", "XLU", "TQQQ", "HYG", "XLK", "TLT", "SHY", "SMH"]
    trade_symbols = ["QQQ", "IEF", "TQQQ", "XLK", "SHY", "SMH"]
    params = {'parts': [{'family': 'vrp_switch', 'symbols': ['^VIX', 'SPY', 'QQQ', 'IEF'], 'params': {'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'TQQQ', 'IEF', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'TLT', 'SPY', 'SHY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['kelly', 'crash_vol'], 'trade_symbols': ['XLK', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.16, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
