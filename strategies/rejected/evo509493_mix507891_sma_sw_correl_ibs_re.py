"""Backlog idea #509493 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp24_sma_switch_495680; evo493729_auto486348_correlation_regime; ix481785_ibs_reversion | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 509493
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp24_sma_switch_495680; evo493729_auto486348_correlation_regime; ix481785_ibs_reversion | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TQQQ", "GLD", "TLT", "SPY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'GLD', 'TLT', 'SPY'], 'params': {'on': 'QQQ', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': ['atr_size', 'market_trend'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': ['chandelier'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['market_trend']
