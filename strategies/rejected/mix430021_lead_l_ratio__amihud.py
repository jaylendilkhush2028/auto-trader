"""Backlog idea #430021 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix371132_lead_lag; g_ratio_xly_xlp_200_tqqq_ief; ix371147_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430021
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix371132_lead_lag; g_ratio_xly_xlp_200_tqqq_ief; ix371147_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "TLT", "SPY", "SHY", "GLD", "XLY", "XLP", "TQQQ", "IEF", "IWM", "SMH"]
    trade_symbols = ["XLK", "GLD", "TQQQ", "IEF", "SMH", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'SHY', 'GLD'], 'params': {'leader': 'HYG', 'n': 38, 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['XLK', 'GLD']}, {'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'TQQQ', 'IEF'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'TLT'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'TLT', 'n': 21, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 4}, 'overlays': ['scale_out'], 'trade_symbols': ['SMH', 'TLT']}], 'risk_parity': False}
    overlays = []
