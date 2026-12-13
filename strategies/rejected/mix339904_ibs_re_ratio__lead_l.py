"""Backlog idea #339904 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp16_ibs_reversion_188374; g_ratio_xhb_spy_200_qld_shy; sp16_lead_lag_189570.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 339904
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp16_ibs_reversion_188374; g_ratio_xhb_spy_200_qld_shy; sp16_lead_lag_189570."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XHB", "SPY", "QLD", "SHY", "HYG", "XLK", "IEF", "DIA"]
    trade_symbols = ["TQQQ", "QLD", "SHY", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'QLD', 'SHY'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'SPY', 'IEF', 'DIA', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
