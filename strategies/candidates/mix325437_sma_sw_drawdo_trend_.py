"""Backlog idea #325437 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp18_sma_switch_213904; g_ddc_qld_15_20; sp18_trend_and_vol_214372.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325437
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp18_sma_switch_213904; g_ddc_qld_15_20; sp18_trend_and_vol_214372."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "QLD", "SHY", "UPRO", "TQQQ", "IEF", "SPY", "GLD"]
    trade_symbols = ["TQQQ", "IEF", "QLD", "SPY", "QQQ", "SHY", "GLD"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'QLD', 'SHY', 'UPRO', 'TQQQ', 'IEF'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'drawdown_control', 'symbols': ['QLD'], 'params': {'max_dd': 0.15, 'reentry': 20}, 'overlays': [], 'trade_symbols': None}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'SHY', 'GLD', 'TQQQ'], 'params': {'on': 'SPY', 'trend': 100, 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'long_n': 158}, 'overlays': ['crash_vol', 'atr_size'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
