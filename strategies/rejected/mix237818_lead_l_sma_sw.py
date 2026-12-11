"""Backlog idea #237818 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_lead_lqd_63_tqqq_ief; sp12_sma_switch_142900.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 237818
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_lead_lqd_63_tqqq_ief; sp12_sma_switch_142900."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "TQQQ", "IEF", "QQQ", "GLD", "SPY"]
    trade_symbols = ["TQQQ", "IEF", "QQQ", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'GLD', 'SPY'], 'params': {'on': 'QQQ', 'n': 160, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['atr_filter', 'market_trend'], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
