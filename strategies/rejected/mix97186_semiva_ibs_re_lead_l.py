"""Backlog idea #97186 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp7_semivariance_regime_74793; sp1_ibs_reversion_19404; auto53483_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 97186
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp7_semivariance_regime_74793; sp1_ibs_reversion_19404; auto53483_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "GLD", "TQQQ", "HYG", "QQQ", "SHY", "TLT", "IEF"]
    trade_symbols = ["SPY", "GLD", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'semivariance_regime', 'symbols': ['SPY', 'GLD'], 'params': {'gauge': 'SPY', 'risk_on': 'SPY', 'risk_off': 'GLD', 'n': 42, 'lookback': 504, 'q': 0.6, 'mode': 'good_out', 'target': 0.2, 'trend': 50, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SPY', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'TLT', 'TQQQ', 'IEF'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
