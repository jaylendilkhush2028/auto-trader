"""Backlog idea #234697 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_ratio_smh_spy_200_tqqq_ief; g_lead_lqd_20_qld_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 234697
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_ratio_smh_spy_200_tqqq_ief; g_lead_lqd_20_qld_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "SPY", "TQQQ", "IEF", "LQD", "QLD", "SHY"]
    trade_symbols = ["TQQQ", "IEF", "QLD", "SHY"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'TQQQ', 'IEF'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': False}
    overlays = []
