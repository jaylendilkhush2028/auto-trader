"""Backlog idea #502499 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp24_trend_and_vol_493949; auto486247_correlation_regime; sp24_protective_aa_493717; auto486227_amihud_regime | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 502499
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp24_trend_and_vol_493949; auto486247_correlation_regime; sp24_protective_aa_493717; auto486227_amihud_regime | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "GLD", "XLY", "XLK", "XLF", "XLE", "XLV", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "TQQQ", "TLT", "SMH", "IWM"]
    trade_symbols = ["SPY", "GLD", "XLY", "TQQQ", "TLT", "QQQ", "XLK", "SMH", "XLV", "IWM", "IEF"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'GLD', 'XLY'], 'params': {'on': 'SPY', 'trend': 250, 'n': 40, 'risk_on': ['XLY'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'SPY', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['IEF'], 'top_k': 4, 'protection': 2, 'n': 198}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['SPY', 'IWM', 'TQQQ'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 42, 'lookback': 252, 'q': 0.8, 'mode': 'rebound', 'trend': 19, 'freq': 'W', 'fast': 3}, 'overlays': [], 'trade_symbols': ['TQQQ']}], 'risk_parity': False}
    overlays = ['market_trend']
