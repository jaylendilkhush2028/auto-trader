"""Backlog idea #500741 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: auto489972_correlation_regime; auto486329_lead_lag; ix491567_ratio_regime | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 500741
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: auto489972_correlation_regime; auto486329_lead_lag; ix491567_ratio_regime | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "TQQQ", "SPY", "QLD", "HYG", "UPRO", "SSO", "EEM", "SHY", "SMH"]
    trade_symbols = ["QLD", "IEF", "SSO", "SMH", "SHY"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'SPY', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'IEF', 'n': 7, 'lookback': 126, 'q': 0.6, 'trend': 160, 'freq': 'D'}, 'overlays': ['chandelier', 'market_trend'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'IEF', 'UPRO', 'SSO'], 'params': {'leader': 'HYG', 'n': 16, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['EEM', 'SPY', 'IEF', 'SHY', 'SMH'], 'params': {'num': 'EEM', 'den': 'SPY', 'n': 144, 'risk_on': ['SMH'], 'risk_off': ['SHY']}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['SMH', 'SHY']}], 'risk_parity': False}
    overlays = ['crash_vol', 'market_trend']
