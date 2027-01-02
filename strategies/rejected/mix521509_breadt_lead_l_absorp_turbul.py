"""Backlog idea #521509 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: g_breadth_multi_200_60_tqqq_ief; g_lead_lqd_20_tqqq_shy; sp25_absorption_regime_517338; sp24_turbulence_regime_498332.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 521509
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: g_breadth_multi_200_60_tqqq_ief; g_lead_lqd_20_tqqq_shy; sp25_absorption_regime_517338; sp24_turbulence_regime_498332."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "TQQQ", "LQD", "SHY", "SMH", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["TQQQ", "IEF", "SHY", "SMH", "IWM", "GLD"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'threshold': 0.6, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'absorption_regime', 'symbols': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC', 'SMH'], 'params': {'members': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC'], 'n': 504, 'top': 1, 'fast': 15, 'slow': 504, 'enter': 0.5, 'exit': 0.0, 'risk_on': 'SMH', 'risk_off': 'cash', 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH']}, {'family': 'turbulence_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'IWM', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'lookback': 504, 'smooth': 21, 'rank_n': 756, 'off_q': 0.7, 'on_q': 0.6, 'risk_on': 'IWM', 'risk_off': 'GLD', 'trend': 200, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['IWM', 'GLD']}], 'risk_parity': True}
    overlays = []
