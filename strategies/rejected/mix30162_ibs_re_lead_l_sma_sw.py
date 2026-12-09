"""Backlog idea #30162 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_20390; sp1_lead_lag_23438; g_lrs_spy_150_qld_gld.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30162
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_20390; sp1_lead_lag_23438; g_lrs_spy_150_qld_gld."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "LQD", "TLT", "SHY", "SPY", "QLD", "GLD"]
    trade_symbols = ["QQQ", "SHY", "QLD", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.12, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'SPY'], 'params': {'leader': 'LQD', 'n': 88, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'sma_switch', 'symbols': ['SPY', 'QLD', 'GLD'], 'params': {'on': 'SPY', 'n': 150, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': False}
    overlays = []
