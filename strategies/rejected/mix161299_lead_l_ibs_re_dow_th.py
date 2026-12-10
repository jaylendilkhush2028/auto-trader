"""Backlog idea #161299 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: auto57782_lead_lag; sp1_ibs_reversion_19404; sp13_dow_theory_regime_157810.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 161299
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: auto57782_lead_lag; sp1_ibs_reversion_19404; sp13_dow_theory_regime_157810."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "TLT", "UPRO", "TQQQ", "IYT", "SSO"]
    trade_symbols = ["TQQQ", "TLT", "SSO"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'TLT', 'UPRO', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'dow_theory_regime', 'symbols': ['SPY', 'IYT', 'SSO'], 'params': {'industrials': 'SPY', 'transports': 'IYT', 'risk_on': 'SSO', 'risk_off': 'cash', 'n': 20, 'mode': 'confirm', 'ma': 100, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SSO']}], 'risk_parity': False}
    overlays = []
