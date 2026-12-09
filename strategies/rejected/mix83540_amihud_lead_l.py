"""Backlog idea #83540 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix82955_amihud_regime; sp1_lead_lag_21897.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 83540
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix82955_amihud_regime; sp1_lead_lag_21897."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "TQQQ", "IEF", "QQQ", "SHY", "HYG", "XLK", "TLT"]
    trade_symbols = ["TQQQ", "SHY", "IEF"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['SPY', 'TQQQ', 'IEF', 'QQQ', 'SHY'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 5, 'lookback': 353, 'q': 0.7, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 5}, 'overlays': ['atr_filter'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 62, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
