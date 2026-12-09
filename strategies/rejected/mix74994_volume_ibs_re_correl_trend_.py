"""Backlog idea #74994 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp6_volume_reversal_69547; sp1_ibs_reversion_19133; auto57573_correlation_regime; sp6_trend_and_vol_66127.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 74994
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp6_volume_reversal_69547; sp1_ibs_reversion_19133; auto57573_correlation_regime; sp6_trend_and_vol_66127."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "DIA", "TLT", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "IEF", "SMH", "GLD", "QQQ"]
    trade_symbols = ["DIA", "TLT", "TQQQ", "SMH", "GLD", "SPY", "QQQ", "QLD"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['SPY', 'DIA', 'TLT'], 'params': {'gauge': 'SPY', 'risk_on': 'DIA', 'risk_off': 'TLT', 'k': 5, 'vol_n': 200, 'hi': 1.3, 'lo': 0.9, 'move': 0.005, 'mode': 'filter', 'hold': 2, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['DIA', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.99}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'IEF', 'SMH', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'GLD', 'n': 42, 'lookback': 126, 'q': 0.9, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'GLD']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD', 'QLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 80, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['kelly'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
