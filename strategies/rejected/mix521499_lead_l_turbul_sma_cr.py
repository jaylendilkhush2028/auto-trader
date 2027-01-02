"""Backlog idea #521499 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_lead_lqd_20_tqqq_ief; sp24_turbulence_regime_498277; g_cross_tqqq_100_200.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 521499
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_lead_lqd_20_tqqq_ief; sp24_turbulence_regime_498277; g_cross_tqqq_100_200."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "TQQQ", "IEF", "SPY", "IWM", "EFA", "EEM", "SMH", "XLU"]
    trade_symbols = ["TQQQ", "IEF", "SMH", "XLU"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'EFA', 'EEM', 'SMH', 'XLU'], 'params': {'members': ['SPY', 'IWM', 'EFA', 'EEM'], 'lookback': 504, 'smooth': 42, 'rank_n': 756, 'off_q': 0.75, 'on_q': 0.65, 'risk_on': 'SMH', 'risk_off': 'XLU', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'XLU']}, {'family': 'sma_cross', 'symbols': ['TQQQ'], 'params': {'fast': 100, 'slow': 200}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
