"""Backlog idea #161283 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp4_lead_lag_44006; sp13_dow_theory_regime_157806; sp1_ibs_reversion_20056.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 161283
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp4_lead_lag_44006; sp13_dow_theory_regime_157806; sp1_ibs_reversion_20056."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "SHY", "SPY", "IEF", "TLT", "TQQQ", "DIA", "IYT", "SMH"]
    trade_symbols = ["TQQQ", "TLT", "SMH", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'IEF', 'TLT', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'dow_theory_regime', 'symbols': ['DIA', 'IYT', 'SMH', 'IEF'], 'params': {'industrials': 'DIA', 'transports': 'IYT', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 20, 'mode': 'either', 'ma': 50, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
