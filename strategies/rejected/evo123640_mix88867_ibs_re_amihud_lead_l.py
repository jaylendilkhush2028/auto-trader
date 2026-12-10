"""Backlog idea #123640 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_21284; sp5_amihud_regime_51111; sp1_lead_lag_23087 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 123640
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_21284; sp5_amihud_regime_51111; sp1_lead_lag_23087 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "DIA", "SHY", "HYG", "QQQ", "SPY", "TLT"]
    trade_symbols = ["TQQQ", "SHY", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'exit': 0.96}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['DIA', 'TQQQ', 'SHY'], 'params': {'gauge': 'DIA', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 42, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 100, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'TLT', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': True}
    overlays = ['crash_vol']
