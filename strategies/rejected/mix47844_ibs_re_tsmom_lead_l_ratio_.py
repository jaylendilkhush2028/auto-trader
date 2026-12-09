"""Backlog idea #47844 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_19806; g_tsmom_tqqq_252_21_w; sp1_lead_lag_23591; sp1_ratio_regime_23741.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47844
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_19806; g_tsmom_tqqq_252_21_w; sp1_lead_lag_23591; sp1_ratio_regime_23741."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "LQD", "QQQ", "TLT", "SHY", "UPRO", "XLI", "XLU", "SPY", "GLD", "QLD"]
    trade_symbols = ["TQQQ", "UPRO", "SHY", "QLD", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.3, 'exit': 0.4, 'max_hold': 7, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'tsmom', 'symbols': ['TQQQ'], 'params': {'n': 252, 'skip': 21, 'freq': 'W'}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'UPRO'], 'params': {'leader': 'LQD', 'n': 88, 'risk_on': ['UPRO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'GLD', 'QLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 250, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': False}
    overlays = []
