"""Backlog idea #505972 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix481785_ibs_reversion; g_breadth_style_200_60_upro_ief; g_lead_lqd_63_qld_ief | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 505972
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix481785_ibs_reversion; g_breadth_style_200_60_upro_ief; g_lead_lqd_63_qld_ief | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "IWD", "IWF", "IWN", "IWO", "MDY", "SPY", "UPRO", "IEF", "LQD", "QLD"]
    trade_symbols = ["TQQQ", "UPRO", "IEF", "QLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': ['chandelier'], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'UPRO', 'IEF'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'threshold': 0.6, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'IEF'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': False}
    overlays = ['crash_vol']
