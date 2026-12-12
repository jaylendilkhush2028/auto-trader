"""Backlog idea #325455 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_ratio_xrt_xlp_200_tqqq_ief; sp18_trend_and_vol_214339; sp18_protective_aa_214367; sp18_sma_switch_213995.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325455
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_ratio_xrt_xlp_200_tqqq_ief; sp18_trend_and_vol_214339; sp18_protective_aa_214367; sp18_sma_switch_213995."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XRT", "XLP", "TQQQ", "IEF", "QQQ", "GLD", "SPY", "XLK", "SMH", "XLY", "XLV", "IWM", "TLT", "SHY"]
    trade_symbols = ["TQQQ", "IEF", "QQQ", "GLD", "XLK", "SMH", "XLY", "XLV", "IWM", "TLT", "SHY"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XRT', 'XLP', 'TQQQ', 'IEF'], 'params': {'num': 'XRT', 'den': 'XLP', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['QQQ', 'GLD', 'SPY'], 'params': {'on': 'QQQ', 'trend': 200, 'n': 30, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 202}, 'overlays': ['atr_size', 'market_trend'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'SPY', 'TLT'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['TLT'], 'top_k': 8, 'protection': 2, 'n': 126}, 'overlays': [], 'trade_symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'TLT']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'SHY', 'SPY'], 'params': {'on': 'QQQ', 'n': 158, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
