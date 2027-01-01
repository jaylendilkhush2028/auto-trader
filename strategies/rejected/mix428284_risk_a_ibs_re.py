"""Backlog idea #428284 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix369321_risk_appetite_regime; ix369489_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428284
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix369321_risk_appetite_regime; ix369489_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IWM", "EEM", "HYG", "IEF", "TLT", "SHY", "TQQQ", "SMH"]
    trade_symbols = ["TQQQ", "SHY", "SMH"]
    params = {'parts': [{'family': 'risk_appetite_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EEM', 'HYG', 'IEF', 'TLT', 'SHY', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EEM', 'HYG', 'IEF', 'TLT', 'SHY'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'ret_n': 63, 'vol_n': 252, 'smooth': 1, 'mode': 'quantile', 'thr': 0.1, 'lookback': 252, 'q': 0.4, 'trend': 200, 'freq': 'D'}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.12, 'exit': 0.48, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
