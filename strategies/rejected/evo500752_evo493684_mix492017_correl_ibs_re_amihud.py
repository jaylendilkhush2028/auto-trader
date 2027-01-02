"""Backlog idea #500752 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: auto486247_correlation_regime; sp10_ibs_reversion_115959; ix491551_amihud_regime | mutation: add overlay (only while SPY is above its 200-day) | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 500752
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: auto486247_correlation_regime; sp10_ibs_reversion_115959; ix491551_amihud_regime | mutation: add overlay (only while SPY is above its 200-day) | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "TQQQ", "SPY", "TLT", "DIA", "SMH"]
    trade_symbols = ["TQQQ", "TLT", "SMH"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'SPY', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['DIA', 'SMH'], 'params': {'gauge': 'DIA', 'risk_on': 'SMH', 'risk_off': 'cash', 'n': 42, 'lookback': 252, 'q': 0.6, 'mode': 'avoid', 'trend': 0, 'freq': 'W'}, 'overlays': ['atr_filter'], 'trade_symbols': ['SMH']}], 'risk_parity': False}
    overlays = ['market_trend', 'crash_vol']
