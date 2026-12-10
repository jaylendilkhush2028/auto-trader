"""Backlog idea #161374 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp13_dow_theory_regime_157637; sp7_lead_lag_71984; sp1_ibs_reversion_19255.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 161374
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp13_dow_theory_regime_157637; sp7_lead_lag_71984; sp1_ibs_reversion_19255."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "IYT", "TQQQ", "SHY", "HYG", "XLK", "SPY", "IEF"]
    trade_symbols = ["TQQQ", "SHY", "IEF"]
    params = {'parts': [{'family': 'dow_theory_regime', 'symbols': ['XLI', 'IYT', 'TQQQ', 'SHY'], 'params': {'industrials': 'XLI', 'transports': 'IYT', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 126, 'mode': 'confirm', 'ma': 100, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'SPY', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
