"""Backlog idea #430072 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix374666_amihud_regime; ix372974_ibs_reversion; ix371237_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430072
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix374666_amihud_regime; ix372974_ibs_reversion; ix371237_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "XLK", "IEF", "SMH", "HYG", "QQQ", "TLT", "SHY", "IWM", "UPRO"]
    trade_symbols = ["XLK", "IEF", "SMH", "UPRO"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['SPY', 'XLK', 'IEF'], 'params': {'gauge': 'SPY', 'risk_on': 'XLK', 'risk_off': 'IEF', 'n': 5, 'lookback': 252, 'q': 0.85, 'mode': 'avoid', 'trend': 250, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.15, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': ['time_exit'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'TLT', 'SPY', 'SHY', 'IEF', 'IWM', 'UPRO'], 'params': {'leader': 'HYG', 'n': 50, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': True}
    overlays = []
