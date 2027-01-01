"""Backlog idea #428322 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix367647_ibs_reversion; sp14_correlation_regime_167538; ix369337_cycle_state_momentum.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428322
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix367647_ibs_reversion; sp14_correlation_regime_167538; ix369337_cycle_state_momentum."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "IEF", "UPRO", "SPY", "SMH", "QQQ", "QLD", "GLD"]
    trade_symbols = ["XLK", "TQQQ", "IEF", "QLD", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.225, 'exit': 0.448, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF', 'UPRO', 'SPY', 'SMH'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 15, 'lookback': 529, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'cycle_state_momentum', 'symbols': ['QQQ', 'QLD', 'GLD'], 'params': {'gauge': 'QQQ', 'risk_on': 'QLD', 'risk_off': 'GLD', 'slow': 126, 'fast': 63, 'mode': 'learned', 'correction': 0.75, 'rebound': 0.0, 'bear': 0.25, 'window': 0, 'min_obs': 60, 'freq': 'D'}, 'overlays': ['kelly'], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': True}
    overlays = []
