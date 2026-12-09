"""Backlog idea #43605 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_18492; sp3_trend_and_vol_41839; g_mom_sectors_plus_252_0_k1_w.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43605
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_18492; sp3_trend_and_vol_41839; g_mom_sectors_plus_252_0_k1_w."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "SPY", "XLK", "GLD", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ"]
    trade_symbols = ["SMH", "SPY", "XLK", "GLD", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 30, 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'long_n': 176}, 'overlays': ['atr_size'], 'trade_symbols': None}, {'family': 'xs_momentum', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SMH'], 'params': {'n': 252, 'skip': 0, 'top_k': 1, 'freq': 'W', 'abs_filter': False}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
