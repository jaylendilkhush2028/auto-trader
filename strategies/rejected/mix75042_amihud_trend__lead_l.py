"""Backlog idea #75042 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp6_amihud_regime_66345; sp6_trend_and_vol_66053; auto57570_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 75042
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp6_amihud_regime_66345; sp6_trend_and_vol_66053; auto57570_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "UPRO", "TLT", "QQQ", "SHY", "SPY", "GLD", "QLD", "HYG", "XLK", "IEF", "TQQQ"]
    trade_symbols = ["QQQ", "SHY", "SPY", "GLD", "QLD", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'TLT', 'QQQ', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'QQQ', 'risk_off': 'SHY', 'n': 21, 'lookback': 252, 'q': 0.85, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'GLD', 'QQQ', 'QLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
