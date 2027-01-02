"""Backlog idea #519781 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_band_tqqq_200_0p03; g_lead_hyg_20_upro_ief; sp24_turbulence_regime_498242.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519781
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_band_tqqq_200_0p03; g_lead_hyg_20_upro_ief; sp24_turbulence_regime_498242."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "HYG", "UPRO", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SMH", "GLD"]
    trade_symbols = ["TQQQ", "UPRO", "IEF", "SMH", "GLD"]
    params = {'parts': [{'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.03}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'UPRO', 'IEF'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'turbulence_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SMH', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'lookback': 252, 'smooth': 10, 'rank_n': 504, 'off_q': 0.8, 'on_q': 0.7, 'risk_on': 'SMH', 'risk_off': 'GLD', 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'GLD']}], 'risk_parity': True}
    overlays = []
