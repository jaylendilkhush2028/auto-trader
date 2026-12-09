"""Backlog idea #47893 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: evo13496_g_ratio_xli_xlu_50_tqqq_shy; sp1_ibs_reversion_19744; sp1_lead_lag_24419.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47893
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: evo13496_g_ratio_xli_xlu_50_tqqq_shy; sp1_ibs_reversion_19744; sp1_lead_lag_24419."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "TQQQ", "SHY", "QLD", "HYG", "XLK", "IEF", "SPY", "SMH"]
    trade_symbols = ["TQQQ", "SHY", "QLD", "SMH", "IEF"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'TQQQ', 'SHY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 75, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.175, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'SMH'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SMH'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'IEF']}], 'risk_parity': False}
    overlays = []
