"""Backlog idea #30211 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_22882; sp1_ibs_reversion_18780; evo9526_evo9335_g_sbcorr_qqq_ief_21_200.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30211
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_22882; sp1_ibs_reversion_18780; evo9526_evo9335_g_sbcorr_qqq_ief_21_200."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "SHY", "QLD", "TQQQ", "QQQ", "IEF"]
    trade_symbols = ["QLD", "SHY", "TQQQ", "QQQ", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'QLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['breakeven'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.1, 'exit': 0.7, 'max_hold': 7, 'trend': 0}, 'overlays': ['kelly'], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF'], 'params': {'eq': 'QQQ', 'bond': 'IEF', 'n': 48, 'trend': 200}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
