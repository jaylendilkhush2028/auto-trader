"""Backlog idea #431758 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: ix378156_amihud_regime; ix371237_lead_lag; ix376523_xs_momentum; g_ratio_xly_xlp_50_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431758
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: ix378156_amihud_regime; ix371237_lead_lag; ix376523_xs_momentum; g_ratio_xly_xlp_50_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DIA", "XLK", "TLT", "HYG", "QQQ", "SPY", "SHY", "IEF", "IWM", "UPRO", "SMH", "XLY", "XLV", "XLP", "TQQQ"]
    trade_symbols = ["XLK", "TLT", "UPRO", "IEF", "QQQ", "SMH", "XLY", "XLV", "IWM", "TQQQ"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['DIA', 'XLK', 'TLT'], 'params': {'gauge': 'DIA', 'risk_on': 'XLK', 'risk_off': 'TLT', 'n': 52, 'lookback': 756, 'q': 0.85, 'mode': 'rebound', 'trend': 100, 'freq': 'D', 'fast': 5}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'TLT', 'SPY', 'SHY', 'IEF', 'IWM', 'UPRO'], 'params': {'leader': 'HYG', 'n': 50, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'xs_momentum', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'params': {'n': 252, 'skip': 0, 'top_k': 5, 'freq': 'W', 'abs_filter': True}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'TQQQ', 'IEF'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
