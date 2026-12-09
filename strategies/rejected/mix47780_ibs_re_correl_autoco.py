"""Backlog idea #47780 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_20480; sp1_correlation_regime_28202; sp3_autocorr_switch_43128.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47780
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_20480; sp1_correlation_regime_28202; sp3_autocorr_switch_43128."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "IEF", "IWM", "UPRO", "GLD"]
    trade_symbols = ["SMH", "TQQQ", "IEF", "UPRO", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 15, 'lookback': 126, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'autocorr_switch', 'symbols': ['IWM', 'UPRO', 'GLD'], 'params': {'anchor': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'GLD', 'stat': 'ac1', 'n': 504, 'band': 0.0, 'trend_n': 100, 'rev_n': 3, 'neutral': 'on', 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}], 'risk_parity': True}
    overlays = []
