"""Backlog idea #464648 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix401221_correlation_regime; sp10_ibs_reversion_115959; ix435844_sma_switch.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 464648
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix401221_correlation_regime; sp10_ibs_reversion_115959; ix435844_sma_switch."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "SPY", "TQQQ", "QQQ", "SHY", "SSO"]
    trade_symbols = ["TQQQ", "SSO", "SHY"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'SPY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 10, 'lookback': 126, 'q': 0.9, 'trend': 240, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['QQQ', 'QLD', 'SHY', 'SSO'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['SSO'], 'risk_off': ['SHY']}, 'overlays': ['atr_filter'], 'trade_symbols': ['SSO', 'SHY']}], 'risk_parity': False}
    overlays = []
