"""Backlog idea #114174 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp9_vol_of_vol_regime_106611; sp1_ibs_reversion_19250; sp1_lead_lag_22483.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 114174
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp9_vol_of_vol_regime_106611; sp1_ibs_reversion_19250; sp1_lead_lag_22483."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "XLK", "GLD", "TQQQ", "HYG", "IEF", "SPY"]
    trade_symbols = ["XLK", "GLD", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'vol_of_vol_regime', 'symbols': ['QQQ', 'XLK', 'GLD'], 'params': {'gauge': 'QQQ', 'risk_on': 'XLK', 'risk_off': 'GLD', 'vol_n': 21, 'vv_n': 63, 'kind': 'cv', 'lookback': 756, 'q': 0.9, 'mode': 'rising', 'target': 1.25, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['XLK', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 90, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
