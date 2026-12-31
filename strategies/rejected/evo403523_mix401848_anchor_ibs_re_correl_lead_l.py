"""Backlog idea #403523 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: ix90150_anchor_52w; sp13_ibs_reversion_154269; sp20_correlation_regime_238299; g_lead_lqd_63_tqqq_ief | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 403523
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: ix90150_anchor_52w; sp13_ibs_reversion_154269; sp20_correlation_regime_238299; g_lead_lqd_63_tqqq_ief | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "UPRO", "TLT", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SMH", "IEF", "DIA", "SHY", "LQD", "SPY"]
    trade_symbols = ["UPRO", "TLT", "TQQQ", "SHY", "IEF"]
    params = {'parts': [{'family': 'anchor_52w', 'symbols': ['IWM', 'UPRO', 'TLT'], 'params': {'anchor': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'TLT', 'window': 252, 'hist': 2016, 'beta': 1.0, 'mode': 'level', 'freq': 'D', 'thr': 0.92}, 'overlays': ['atr_filter'], 'trade_symbols': ['UPRO', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SMH', 'IEF', 'DIA', 'SHY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 17, 'lookback': 252, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = ['crash_vol']
