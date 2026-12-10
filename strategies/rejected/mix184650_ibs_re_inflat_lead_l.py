"""Backlog idea #184650 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_21284; sp15_inflation_surge_regime_179510; sp1_lead_lag_21755.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 184650
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_21284; sp15_inflation_surge_regime_179510; sp1_lead_lag_21755."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "TIP", "IEF", "DBC", "QQQ", "HYG", "SPY", "GLD", "TLT"]
    trade_symbols = ["TQQQ", "QQQ", "DBC", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'exit': 0.96}, 'overlays': [], 'trade_symbols': None}, {'family': 'inflation_surge_regime', 'symbols': ['TIP', 'IEF', 'DBC', 'QQQ'], 'params': {'gauge': 'both', 'growth': 'QQQ', 'hedge': 'DBC', 'n': 189, 'signal': 'pct', 'thr': 0.3, 'lookback': 252, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QQQ', 'DBC']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'TQQQ', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
