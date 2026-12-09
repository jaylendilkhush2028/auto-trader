"""Backlog idea #47786 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: evo13493_g_ratio_xli_xlu_50_tqqq_shy; sp1_ibs_reversion_20793; sp1_lead_lag_23088.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47786
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: evo13493_g_ratio_xli_xlu_50_tqqq_shy; sp1_ibs_reversion_20793; sp1_lead_lag_23088."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "TQQQ", "SHY", "SPY", "UPRO", "LQD", "QQQ", "QLD"]
    trade_symbols = ["TQQQ", "SHY", "UPRO", "QLD"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'TQQQ', 'SHY', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'exit': 0.4, 'entry': 0.16}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'QLD', 'SPY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': True}
    overlays = []
