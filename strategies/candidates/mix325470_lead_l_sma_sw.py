"""Backlog idea #325470 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_lead_lqd_20_qld_shy; sp18_sma_switch_213875.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325470
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_lead_lqd_20_qld_shy; sp18_sma_switch_213875."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QLD", "SHY", "QQQ", "SPY", "IEF", "XLK"]
    trade_symbols = ["QLD", "SHY", "XLK"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'SPY', 'IEF', 'XLK', 'SHY'], 'params': {'on': 'QQQ', 'n': 192, 'risk_on': ['XLK'], 'risk_off': ['SHY']}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'SHY']}], 'risk_parity': False}
    overlays = []
