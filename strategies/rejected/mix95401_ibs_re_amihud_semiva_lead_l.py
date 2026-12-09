"""Backlog idea #95401 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp1_ibs_reversion_18807; sp6_amihud_regime_67373; sp7_semivariance_regime_74337; sp1_lead_lag_24315.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 95401
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp1_ibs_reversion_18807; sp6_amihud_regime_67373; sp7_semivariance_regime_74337; sp1_lead_lag_24315."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "IWM", "UPRO", "TLT", "QQQ", "SPY", "GLD", "HYG", "SHY"]
    trade_symbols = ["TQQQ", "UPRO", "TLT", "GLD", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'TLT', 'QQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'TLT', 'n': 21, 'lookback': 315, 'q': 0.85, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}, {'family': 'semivariance_regime', 'symbols': ['SPY', 'TQQQ', 'GLD'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 21, 'lookback': 126, 'q': 0.8, 'mode': 'switch', 'target': 0.15, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
