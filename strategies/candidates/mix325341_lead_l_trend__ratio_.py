"""Backlog idea #325341 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_lead_lqd_20_tqqq_ief; sp18_trend_and_vol_214201; g_ratio_smh_spy_200_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325341
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_lead_lqd_20_tqqq_ief; sp18_trend_and_vol_214201; g_ratio_smh_spy_200_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "TQQQ", "IEF", "SPY", "QQQ", "GLD", "SMH", "SHY"]
    trade_symbols = ["TQQQ", "IEF", "SPY", "QQQ", "GLD", "SMH", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD', 'SMH'], 'params': {'on': 'SPY', 'trend': 200, 'n': 40, 'risk_on': ['SMH'], 'risk_off': ['GLD']}, 'overlays': ['atr_filter', 'market_trend'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'TQQQ', 'SHY'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
