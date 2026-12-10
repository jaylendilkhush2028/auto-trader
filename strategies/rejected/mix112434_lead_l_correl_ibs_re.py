"""Backlog idea #112434 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_lead_lqd_20_tqqq_ief; sp8_correlation_regime_91157; sp1_ibs_reversion_20831.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 112434
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_lead_lqd_20_tqqq_ief; sp8_correlation_regime_91157; sp1_ibs_reversion_20831."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "TQQQ", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "SPY", "SMH", "TLT", "GLD"]
    trade_symbols = ["TQQQ", "IEF", "SMH", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF', 'UPRO', 'SPY', 'SMH', 'TLT', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'GLD', 'n': 15, 'lookback': 529, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.64, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
