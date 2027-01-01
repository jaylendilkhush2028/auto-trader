"""Backlog idea #439945 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: ix380087_ratio_regime; sp23_stock_bond_corr_regime_431737; ix371175_amihud_regime; ix378241_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 439945
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: ix380087_ratio_regime; sp23_stock_bond_corr_regime_431737; ix371175_amihud_regime; ix378241_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "XLK", "GLD", "SHY", "TQQQ", "TLT", "DIA", "HYG", "QQQ", "IEF", "SPY"]
    trade_symbols = ["TQQQ", "TLT", "XLK", "SHY"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'XLK', 'GLD', 'SHY', 'TQQQ', 'TLT'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 60, 'risk_on': ['TQQQ'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 4, 'trend': 160}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['DIA', 'TQQQ', 'SHY'], 'params': {'gauge': 'DIA', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 22, 'lookback': 315, 'q': 0.6, 'mode': 'rebound', 'trend': 100, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'TLT', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 78, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': True}
    overlays = []
