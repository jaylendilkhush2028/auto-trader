"""Backlog idea #438226 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp23_carry_unwind_regime_432718; sp23_seasonal_switch_432529; g_band_tqqq_200_0p05; g_lead_lqd_20_qld_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 438226
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp23_carry_unwind_regime_432718; sp23_seasonal_switch_432529; g_band_tqqq_200_0p05; g_lead_lqd_20_qld_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["FXY", "QLD", "GLD", "SMH", "TLT", "IEF", "SPY", "TQQQ", "LQD", "SHY"]
    trade_symbols = ["QLD", "GLD", "SMH", "TLT", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'carry_unwind_regime', 'symbols': ['FXY', 'QLD', 'GLD'], 'params': {'funding': 'FXY', 'target': 'none', 'n': 15, 'vol_n': 126, 'enter': 2.0, 'exit': 0.25, 'risk_on': 'QLD', 'risk_off': 'GLD', 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'seasonal_switch', 'symbols': ['SMH', 'TLT', 'GLD', 'IEF', 'SPY'], 'params': {'risky': ['SMH'], 'safe': ['TLT'], 'months': [10, 11, 12, 1, 2, 3, 4, 5, 6, 7]}, 'overlays': [], 'trade_symbols': ['SMH', 'TLT', 'GLD']}, {'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.05}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': True}
    overlays = []
