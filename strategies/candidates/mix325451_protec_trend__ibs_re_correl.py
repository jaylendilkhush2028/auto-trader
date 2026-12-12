"""Backlog idea #325451 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp18_protective_aa_214382; sp18_trend_and_vol_214372; sp10_ibs_reversion_115959; sp17_correlation_regime_202787.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325451
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp18_protective_aa_214382; sp18_trend_and_vol_214372; sp10_ibs_reversion_115959; sp17_correlation_regime_202787."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "TLT", "GLD", "SPY", "SHY", "TQQQ", "XLF", "XLE", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "TLT", "GLD", "SPY", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'TLT', 'GLD', 'SPY'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['GLD'], 'top_k': 4, 'protection': 2, 'n': 158}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'TLT', 'GLD']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'SHY', 'GLD', 'TQQQ'], 'params': {'on': 'SPY', 'trend': 100, 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'long_n': 158}, 'overlays': ['crash_vol', 'atr_size'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'TLT', 'IEF', 'SHY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 10, 'lookback': 126, 'q': 0.75, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
