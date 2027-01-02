"""Backlog idea #513271 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: g_band_tqqq_200_0p03; g_ratio_xhb_spy_50_tqqq_ief; g_lead_lqd_20_upro_ief; sp24_dispersion_rotation_497260.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 513271
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: g_band_tqqq_200_0p03; g_ratio_xhb_spy_50_tqqq_ief; g_lead_lqd_20_upro_ief; sp24_dispersion_rotation_497260."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XHB", "SPY", "IEF", "LQD", "UPRO", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY", "GLD"]
    trade_symbols = ["TQQQ", "IEF", "UPRO", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'parts': [{'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.03}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'TQQQ', 'IEF'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'UPRO', 'IEF'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'dispersion_rotation', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'GLD', 'disp_n': 63, 'lookback': 1008, 'q': 0.3, 'mom_n': 126, 'skip': 3, 'top_k': 2, 'high_mode': 'reversal', 'rev_n': 756, 'freq': 'M'}, 'overlays': ['market_trend'], 'trade_symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB']}], 'risk_parity': True}
    overlays = []
