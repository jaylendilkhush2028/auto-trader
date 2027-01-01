"""Backlog idea #430126 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: ix371180_supertrend; ix371206_amihud_regime; ix374633_stock_bond_corr_regime; ix373038_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430126
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: ix371180_supertrend; ix371206_amihud_regime; ix374633_stock_bond_corr_regime; ix373038_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "IWM", "UPRO", "GLD", "QLD", "SHY", "QQQ", "TLT", "LQD", "SPY", "DIA", "IEF"]
    trade_symbols = ["TQQQ", "QLD", "SHY", "QQQ", "TLT", "GLD", "UPRO", "IEF"]
    params = {'parts': [{'family': 'supertrend', 'symbols': ['TQQQ'], 'params': {'n': 8}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'GLD', 'QLD', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'QLD', 'risk_off': 'SHY', 'n': 5, 'lookback': 76, 'q': 0.9, 'mode': 'avoid', 'trend': 200, 'freq': 'D'}, 'overlays': ['atr_size'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'GLD'], 'params': {'eq': 'QQQ', 'bond': 'GLD', 'n': 6, 'trend': 150}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'SPY', 'TLT', 'TQQQ', 'GLD', 'DIA', 'UPRO', 'IEF'], 'params': {'leader': 'LQD', 'n': 454, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': False}
    overlays = []
