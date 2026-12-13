"""Backlog idea #345241 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: g_sma_qld_250_w; g_ddc_tqqq_15_20; sp10_ibs_reversion_115959; sp5_correlation_regime_50218.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 345241
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: g_sma_qld_250_w; g_ddc_tqqq_15_20; sp10_ibs_reversion_115959; sp5_correlation_regime_50218."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "GLD"]
    trade_symbols = ["QLD", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'sma_trend', 'symbols': ['QLD'], 'params': {'n': 250, 'freq': 'W'}, 'overlays': [], 'trade_symbols': None}, {'family': 'drawdown_control', 'symbols': ['TQQQ'], 'params': {'max_dd': 0.15, 'reentry': 20}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 12, 'lookback': 88, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
