"""Backlog idea #76298 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_lead_lag_24088; auto57568_sma_switch.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 76298
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_lead_lag_24088; auto57568_sma_switch."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "TLT", "SHY", "GLD", "UPRO", "TQQQ", "IEF", "SPY"]
    trade_symbols = ["UPRO", "GLD", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'GLD', 'UPRO'], 'params': {'leader': 'LQD', 'n': 132, 'risk_on': ['UPRO'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'IEF', 'SPY'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
