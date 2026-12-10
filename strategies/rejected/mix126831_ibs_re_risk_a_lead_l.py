"""Backlog idea #126831 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_20910; sp10_risk_appetite_regime_120478; sp1_lead_lag_24046.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 126831
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_20910; sp10_risk_appetite_regime_120478; sp1_lead_lag_24046."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "QQQ", "IWM", "EEM", "HYG", "IEF", "TLT", "SHY", "GLD", "LQD"]
    trade_symbols = ["TQQQ", "SPY", "GLD", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'exit': 0.64}, 'overlays': [], 'trade_symbols': None}, {'family': 'risk_appetite_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EEM', 'HYG', 'IEF', 'TLT', 'SHY', 'GLD'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EEM', 'HYG', 'IEF', 'TLT', 'SHY'], 'risk_on': 'SPY', 'risk_off': 'GLD', 'ret_n': 21, 'vol_n': 21, 'smooth': 10, 'mode': 'level', 'thr': -0.1, 'lookback': 756, 'q': 0.3, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SPY', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'TLT', 'TQQQ', 'SPY'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
