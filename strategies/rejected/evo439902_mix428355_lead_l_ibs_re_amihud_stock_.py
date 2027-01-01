"""Backlog idea #439902 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_lead_xlu_63_sso_ief; sp10_ibs_reversion_115959; sp18_amihud_regime_215962; ix369374_stock_bond_corr_regime | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 439902
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_lead_xlu_63_sso_ief; sp10_ibs_reversion_115959; sp18_amihud_regime_215962; ix369374_stock_bond_corr_regime | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLU", "SSO", "IEF", "TQQQ", "IWM", "SMH", "GLD", "QQQ", "QLD", "SPY", "SHY"]
    trade_symbols = ["SSO", "IEF", "TQQQ", "GLD", "QQQ", "SHY", "QLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XLU', 'SSO', 'IEF'], 'params': {'leader': 'XLU', 'n': 63, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': True}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 34, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'QLD', 'SPY', 'SHY'], 'params': {'eq': 'QLD', 'bond': 'SHY', 'n': 10, 'trend': 150}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'SHY', 'QLD']}], 'risk_parity': False}
    overlays = ['crash_vol']
