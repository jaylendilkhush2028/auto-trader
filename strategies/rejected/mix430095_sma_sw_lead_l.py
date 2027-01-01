"""Backlog idea #430095 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix372969_sma_switch; g_lead_lqd_20_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430095
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix372969_sma_switch; g_lead_lqd_20_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TQQQ", "GLD", "XLK", "SPY", "QLD", "LQD", "SHY"]
    trade_symbols = ["QLD", "GLD", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'GLD', 'XLK', 'SPY', 'QLD'], 'params': {'on': 'QQQ', 'n': 94, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol', 'scale_out', 'chandelier'], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
