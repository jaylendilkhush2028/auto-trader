"""Backlog idea #519785 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp24_turbulence_regime_498286; g_band_tqqq_200_0p05.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519785
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp24_turbulence_regime_498286; g_band_tqqq_200_0p05."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "IWM", "EFA", "EEM", "SMH", "TQQQ"]
    trade_symbols = ["SMH", "TQQQ"]
    params = {'parts': [{'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'EFA', 'EEM', 'SMH'], 'params': {'members': ['SPY', 'IWM', 'EFA', 'EEM'], 'lookback': 756, 'smooth': 5, 'rank_n': 252, 'off_q': 0.9, 'on_q': 0.7, 'risk_on': 'SMH', 'risk_off': 'cash', 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH']}, {'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.05}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
