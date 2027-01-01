"""Backlog idea #417686 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp17_correlation_regime_202509; sp19_ibs_reversion_221085; g_lead_hyg_20_tqqq_ief; ix344528_anchor_52w.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 417686
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp17_correlation_regime_202509; sp19_ibs_reversion_221085; g_lead_hyg_20_tqqq_ief; ix344528_anchor_52w."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "GLD", "TLT", "SPY", "TQQQ", "HYG"]
    trade_symbols = ["TQQQ", "GLD", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'GLD', 'TLT', 'SPY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 4, 'lookback': 126, 'q': 0.6, 'trend': 70, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'IEF'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'anchor_52w', 'symbols': ['SPY', 'TQQQ', 'GLD'], 'params': {'anchor': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'window': 126, 'hist': 'all', 'beta': 1.0, 'mode': 'level', 'freq': 'W', 'thr': 0.96, 'lookback': 630}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
