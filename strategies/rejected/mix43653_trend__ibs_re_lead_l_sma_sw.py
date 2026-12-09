"""Backlog idea #43653 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp3_trend_and_vol_42108; sp1_ibs_reversion_18928; sp1_lead_lag_23268; g_lrs_qqq_250_tqqq_gld.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43653
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp3_trend_and_vol_42108; sp1_ibs_reversion_18928; sp1_lead_lag_23268; g_lrs_qqq_250_tqqq_gld."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "XLK", "GLD", "SMH", "LQD", "QQQ", "IEF", "IWM", "TQQQ"]
    trade_symbols = ["SPY", "XLK", "GLD", "SMH", "TQQQ"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 32, 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'long_n': 202}, 'overlays': ['atr_size'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.225, 'exit': 0.7, 'max_hold': 2, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'IEF', 'IWM', 'SMH', 'GLD'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['SMH'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SMH', 'GLD']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'GLD'], 'params': {'on': 'QQQ', 'n': 250, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
