"""Backlog idea #164415 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp7_lead_lag_72161; sp6_amihud_regime_68191; sp13_dow_theory_regime_158080; sp7_ibs_reversion_70539.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 164415
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp7_lead_lag_72161; sp6_amihud_regime_68191; sp13_dow_theory_regime_158080; sp7_ibs_reversion_70539."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "SHY", "SPY", "SMH", "TQQQ", "DIA", "XLI", "IYT", "TLT"]
    trade_symbols = ["TQQQ", "SHY", "QQQ", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'SPY', 'SMH', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'amihud_regime', 'symbols': ['SPY', 'DIA', 'SHY', 'TQQQ'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 21, 'lookback': 126, 'q': 0.75, 'mode': 'rebound', 'trend': 0, 'freq': 'W', 'fast': 1}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'dow_theory_regime', 'symbols': ['XLI', 'IYT', 'QQQ', 'TLT'], 'params': {'industrials': 'XLI', 'transports': 'IYT', 'risk_on': 'QQQ', 'risk_off': 'TLT', 'n': 20, 'mode': 'either', 'ma': 100, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
