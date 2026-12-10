"""Backlog idea #184656 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp9_amihud_regime_105356; sp15_inflation_surge_regime_179623; sp1_ibs_reversion_21168; sp1_lead_lag_23077.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 184656
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp9_amihud_regime_105356; sp15_inflation_surge_regime_179623; sp1_ibs_reversion_21168; sp1_lead_lag_23077."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "IWM", "UPRO", "DBC", "TIP", "TQQQ", "HYG", "QQQ", "IEF", "GLD"]
    trade_symbols = ["UPRO", "SPY", "TIP", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['SPY', 'IWM', 'UPRO'], 'params': {'gauge': 'SPY', 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 42, 'lookback': 315, 'q': 0.8, 'mode': 'rebound', 'trend': 30, 'freq': 'W', 'fast': 3}, 'overlays': [], 'trade_symbols': ['UPRO']}, {'family': 'inflation_surge_regime', 'symbols': ['DBC', 'SPY', 'TIP'], 'params': {'gauge': 'commodities', 'growth': 'SPY', 'hedge': 'TIP', 'n': 189, 'signal': 'ret', 'thr': 0.04, 'lookback': 756, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SPY', 'TIP']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
