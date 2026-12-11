"""Backlog idea #237769 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: g_lead_lqd_20_tqqq_shy; g_ratio_xly_xlp_50_tqqq_shy; sp11_tug_of_war_regime_133582; g_band_tqqq_200_0p05.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 237769
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: g_lead_lqd_20_tqqq_shy; g_ratio_xly_xlp_50_tqqq_shy; sp11_tug_of_war_regime_133582; g_band_tqqq_200_0p05."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "TQQQ", "SHY", "XLY", "XLP", "SPY", "QLD"]
    trade_symbols = ["TQQQ", "SHY", "QLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'TQQQ', 'SHY'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'tug_of_war_regime', 'symbols': ['SPY', 'QLD', 'SHY'], 'params': {'gauge': 'SPY', 'risk_on': 'QLD', 'risk_off': 'SHY', 'n': 10, 'mode': 'smi', 'ma': 50, 'thr': 0.0, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.05}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
