"""Backlog idea #325362 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp18_trend_and_vol_214255; g_lead_lqd_63_qld_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325362
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp18_trend_and_vol_214255; g_lead_lqd_63_qld_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "GLD", "SPY", "SMH", "LQD", "QLD", "SHY"]
    trade_symbols = ["SPY", "GLD", "QLD", "SHY"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['QQQ', 'GLD', 'SPY', 'SMH'], 'params': {'on': 'QQQ', 'trend': 200, 'n': 80, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'SHY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': False}
    overlays = []
