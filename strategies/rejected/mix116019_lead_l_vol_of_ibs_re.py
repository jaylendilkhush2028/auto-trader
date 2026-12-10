"""Backlog idea #116019 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: auto57358_lead_lag; sp9_vol_of_vol_regime_106931; sp1_ibs_reversion_21284.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 116019
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: auto57358_lead_lag; sp9_vol_of_vol_regime_106931; sp1_ibs_reversion_21284."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "SPY", "XLY", "TQQQ", "QQQ", "SSO"]
    trade_symbols = ["TQQQ", "IEF", "SSO"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'XLY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'vol_of_vol_regime', 'symbols': ['QQQ', 'SSO', 'IEF'], 'params': {'gauge': 'QQQ', 'risk_on': 'SSO', 'risk_off': 'IEF', 'vol_n': 10, 'vv_n': 42, 'kind': 'cv', 'lookback': 756, 'q': 0.8, 'mode': 'rising', 'target': 1.5, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'exit': 0.96}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
