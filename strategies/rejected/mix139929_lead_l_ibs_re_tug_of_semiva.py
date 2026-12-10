"""Backlog idea #139929 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_23587; sp1_ibs_reversion_21058; sp11_tug_of_war_regime_133168; sp7_semivariance_regime_74258.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 139929
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_23587; sp1_ibs_reversion_21058; sp11_tug_of_war_regime_133168; sp7_semivariance_regime_74258."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "XLK", "IEF", "QQQ", "TQQQ", "TLT", "SPY", "IWM", "SHY"]
    trade_symbols = ["TQQQ", "TLT", "XLK", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'IEF', 'QQQ', 'TQQQ', 'TLT', 'SPY'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'tug_of_war_regime', 'symbols': ['IWM', 'XLK', 'TLT'], 'params': {'gauge': 'IWM', 'risk_on': 'XLK', 'risk_off': 'TLT', 'n': 10, 'mode': 'divergence', 'ma': 10, 'thr': 0.02, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'semivariance_regime', 'symbols': ['IWM', 'TQQQ', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 42, 'lookback': 756, 'q': 0.75, 'mode': 'switch', 'target': 0.15, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
