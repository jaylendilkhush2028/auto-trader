"""Backlog idea #513257 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_lead_xly_20_tqqq_ief; g_breadth_multi_200_50_qld_ief; sp24_dispersion_rotation_497224; g_band_tqqq_200_0p05.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 513257
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_lead_xly_20_tqqq_ief; g_breadth_multi_200_50_qld_ief; sp24_dispersion_rotation_497224; g_band_tqqq_200_0p05."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLY", "TQQQ", "IEF", "SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "QLD", "XLK", "XLF", "XLE", "XLV", "XLP", "XLI", "XLU", "XLB", "SSO"]
    trade_symbols = ["TQQQ", "IEF", "QLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XLY', 'TQQQ', 'IEF'], 'params': {'leader': 'XLY', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'QLD'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'dispersion_rotation', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'GLD', 'disp_n': 12, 'lookback': 756, 'q': 0.6, 'mom_n': 252, 'skip': 0, 'top_k': 6, 'high_mode': 'index', 'rev_n': 504, 'freq': 'W'}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO']}, {'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.05}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
