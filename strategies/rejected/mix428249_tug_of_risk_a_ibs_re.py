"""Backlog idea #428249 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix367680_tug_of_war_regime; ix369321_risk_appetite_regime; sp10_ibs_reversion_115959.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428249
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix367680_tug_of_war_regime; ix369321_risk_appetite_regime; sp10_ibs_reversion_115959."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "UPRO", "IEF", "QQQ", "IWM", "EEM", "HYG", "TLT", "SHY", "TQQQ"]
    trade_symbols = ["UPRO", "IEF", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'tug_of_war_regime', 'symbols': ['SPY', 'UPRO', 'IEF'], 'params': {'gauge': 'SPY', 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 10, 'mode': 'divergence', 'ma': 50, 'thr': 0.02, 'trend': 50, 'freq': 'D'}, 'overlays': ['scale_out'], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'risk_appetite_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EEM', 'HYG', 'IEF', 'TLT', 'SHY', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EEM', 'HYG', 'IEF', 'TLT', 'SHY'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'ret_n': 63, 'vol_n': 252, 'smooth': 1, 'mode': 'quantile', 'thr': 0.1, 'lookback': 252, 'q': 0.4, 'trend': 200, 'freq': 'D'}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
