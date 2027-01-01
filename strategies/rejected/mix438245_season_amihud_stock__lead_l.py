"""Backlog idea #438245 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp23_seasonal_switch_432483; ix371104_amihud_regime; sp23_stock_bond_corr_regime_431975; ix371188_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 438245
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp23_seasonal_switch_432483; ix371104_amihud_regime; sp23_stock_bond_corr_regime_431975; ix371188_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "IEF", "GLD", "SHY", "SPY", "IWM", "TQQQ", "QQQ", "TLT", "SSO", "HYG"]
    trade_symbols = ["SMH", "IEF", "GLD", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'seasonal_switch', 'symbols': ['SMH', 'IEF', 'GLD', 'SHY', 'SPY'], 'params': {'risky': ['SMH'], 'safe': ['GLD'], 'months': [10, 11, 12, 1, 2, 3, 4, 5, 6, 7]}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'IEF', 'GLD']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 42, 'lookback': 76, 'q': 0.6, 'mode': 'rebound', 'trend': 250, 'freq': 'W', 'fast': 5}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO', 'GLD', 'SMH', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 16, 'trend': 800}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 48, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
