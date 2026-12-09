"""Backlog idea #81760 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp5_amihud_regime_51268; sp1_lead_lag_24078.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 81760
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp5_amihud_regime_51268; sp1_lead_lag_24078."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "TQQQ", "IEF", "HYG", "QQQ", "SHY", "SMH", "QLD"]
    trade_symbols = ["TQQQ", "IEF", "SHY"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['SPY', 'TQQQ', 'IEF'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 5, 'lookback': 504, 'q': 0.7, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'SMH', 'QLD', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
