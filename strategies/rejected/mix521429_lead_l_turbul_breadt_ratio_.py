"""Backlog idea #521429 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_lead_hyg_20_upro_ief; sp24_turbulence_regime_498242; g_breadth_multi_200_50_tqqq_ief; g_ratio_xhb_spy_200_qld_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 521429
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_lead_hyg_20_upro_ief; sp24_turbulence_regime_498242; g_breadth_multi_200_50_tqqq_ief; g_ratio_xhb_spy_200_qld_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "UPRO", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SMH", "GLD", "SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "TLT", "TQQQ", "XHB", "QLD", "SHY"]
    trade_symbols = ["UPRO", "IEF", "SMH", "GLD", "TQQQ", "QLD", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'UPRO', 'IEF'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'turbulence_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SMH', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'lookback': 252, 'smooth': 10, 'rank_n': 504, 'off_q': 0.8, 'on_q': 0.7, 'risk_on': 'SMH', 'risk_off': 'GLD', 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'GLD']}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'QLD', 'SHY'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': False}
    overlays = []
