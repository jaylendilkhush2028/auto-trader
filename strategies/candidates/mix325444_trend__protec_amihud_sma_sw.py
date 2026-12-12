"""Backlog idea #325444 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp18_trend_and_vol_214149; sp18_protective_aa_214222; sp15_amihud_regime_178373; sp18_sma_switch_213938.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325444
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp18_trend_and_vol_214149; sp18_protective_aa_214222; sp15_amihud_regime_178373; sp18_sma_switch_213938."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "XLK", "GLD", "QQQ", "SMH", "XLY", "XLV", "IWM", "IEF", "TQQQ"]
    trade_symbols = ["SPY", "XLK", "GLD", "QQQ", "SMH", "XLY", "XLV", "IWM", "IEF", "TQQQ"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD'], 'params': {'on': 'SPY', 'trend': 188, 'n': 32, 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'long_n': 315}, 'overlays': ['atr_size'], 'trade_symbols': None}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'SPY'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['IEF'], 'top_k': 8, 'protection': 2, 'n': 252}, 'overlays': [], 'trade_symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 42, 'lookback': 151, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 4}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'GLD', 'SPY'], 'params': {'on': 'QQQ', 'n': 500, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['atr_filter', 'crash_vol'], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
