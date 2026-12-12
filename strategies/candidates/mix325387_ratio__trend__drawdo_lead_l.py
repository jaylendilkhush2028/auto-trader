"""Backlog idea #325387 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: g_ratio_xhb_spy_50_qld_ief; sp18_trend_and_vol_214315; sp18_drawdown_control_214271; g_lead_lqd_20_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325387
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: g_ratio_xhb_spy_50_qld_ief; sp18_trend_and_vol_214315; sp18_drawdown_control_214271; g_lead_lqd_20_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XHB", "SPY", "QLD", "IEF", "QQQ", "GLD", "LQD", "TQQQ", "SHY"]
    trade_symbols = ["QLD", "IEF", "SPY", "QQQ", "GLD", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'QLD', 'IEF'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'trend': 320, 'n': 50, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['atr_filter'], 'trade_symbols': None}, {'family': 'drawdown_control', 'symbols': ['QQQ'], 'params': {'max_dd': 0.06, 'reentry': 30}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
