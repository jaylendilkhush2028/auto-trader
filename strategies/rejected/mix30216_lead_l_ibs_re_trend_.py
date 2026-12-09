"""Backlog idea #30216 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_22370; sp1_ibs_reversion_19810; evo9387_g_trendvol_spy_100_20_spy_gld.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30216
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_22370; sp1_ibs_reversion_19810; evo9387_g_trendvol_spy_100_20_spy_gld."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "IEF", "SSO", "TQQQ", "SPY", "GLD"]
    trade_symbols = ["SSO", "IEF", "TQQQ", "SPY", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SSO'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.1, 'exit': 0.99, 'max_hold': 4, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'GLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 30, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
