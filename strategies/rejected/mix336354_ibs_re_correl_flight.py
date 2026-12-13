"""Backlog idea #336354 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp19_ibs_reversion_220114; auto57239_correlation_regime; sp18_flight_to_safety_regime_217018.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 336354
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp19_ibs_reversion_220114; auto57239_correlation_regime; sp18_flight_to_safety_regime_217018."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "GLD", "SHY", "QQQ", "QLD"]
    trade_symbols = ["TQQQ", "GLD", "QLD", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.128, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 12, 'lookback': 88, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'flight_to_safety_regime', 'symbols': ['GLD', 'QQQ', 'QLD', 'IEF'], 'params': {'stock': 'QQQ', 'haven': 'GLD', 'risk_on': 'QLD', 'risk_off': 'IEF', 'z': 1.5, 'vol': 63, 'n': 42, 'k': 4, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': False}
    overlays = []
