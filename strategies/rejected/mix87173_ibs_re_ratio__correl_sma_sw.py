"""Backlog idea #87173 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: ix47242_ibs_reversion; g_ratio_xli_xlu_50_tqqq_ief; auto57366_correlation_regime; sp6_sma_switch_62743.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 87173
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: ix47242_ibs_reversion; g_ratio_xli_xlu_50_tqqq_ief; auto57366_correlation_regime; sp6_sma_switch_62743."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLI", "XLU", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLB", "SPY", "GLD", "QLD"]
    trade_symbols = ["TQQQ", "IEF", "GLD", "XLK"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.84, 'max_hold': 25, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'TQQQ', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 15, 'lookback': 126, 'q': 0.85, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'sma_switch', 'symbols': ['SPY', 'QLD', 'GLD', 'XLK'], 'params': {'on': 'SPY', 'n': 150, 'risk_on': ['XLK'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': ['XLK', 'GLD']}], 'risk_parity': False}
    overlays = []
