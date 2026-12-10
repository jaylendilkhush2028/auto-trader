"""Backlog idea #114168 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp9_vol_of_vol_regime_106680; sp1_ibs_reversion_18807; auto53483_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 114168
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp9_vol_of_vol_regime_106680; sp1_ibs_reversion_18807; auto53483_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DIA", "XLK", "GLD", "TQQQ", "HYG", "QQQ", "SHY", "SPY", "TLT", "IEF"]
    trade_symbols = ["XLK", "GLD", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'vol_of_vol_regime', 'symbols': ['DIA', 'XLK', 'GLD'], 'params': {'gauge': 'DIA', 'risk_on': 'XLK', 'risk_off': 'GLD', 'vol_n': 5, 'vv_n': 21, 'kind': 'dlog', 'lookback': 252, 'q': 0.7, 'mode': 'scale', 'target': 1.25, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['XLK', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'TLT', 'TQQQ', 'IEF'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
