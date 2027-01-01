"""Backlog idea #438176 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix379978_stock_bond_corr_regime; ix371175_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 438176
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix379978_stock_bond_corr_regime; ix371175_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "IEF", "TLT", "GLD", "TQQQ", "DIA", "SHY"]
    trade_symbols = ["QQQ", "IEF", "TLT", "GLD", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'TLT', 'GLD', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 5, 'trend': 200}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['DIA', 'TQQQ', 'SHY'], 'params': {'gauge': 'DIA', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 22, 'lookback': 315, 'q': 0.6, 'mode': 'rebound', 'trend': 100, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
