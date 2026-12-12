"""Backlog idea #325412 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp18_trend_and_vol_214208; g_lead_lqd_20_upro_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325412
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp18_trend_and_vol_214208; g_lead_lqd_20_upro_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "XLK", "GLD", "LQD", "UPRO", "SHY"]
    trade_symbols = ["SPY", "XLK", "GLD", "UPRO", "SHY"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD'], 'params': {'on': 'SPY', 'trend': 300, 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'long_n': 126}, 'overlays': ['atr_size', 'market_trend'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'UPRO', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}], 'risk_parity': False}
    overlays = []
