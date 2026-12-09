"""Backlog idea #43628 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_correlation_regime_27806; auto13675_vix_term_structure; sp1_lead_lag_22175; sp3_protective_aa_41848.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43628
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_correlation_regime_27806; auto13675_vix_term_structure; sp1_lead_lag_22175; sp3_protective_aa_41848."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "^VIX", "^VIX3M", "QLD", "TLT", "SPY", "HYG", "IEF", "TQQQ", "QQQ", "SMH", "IWM", "GLD"]
    trade_symbols = ["UPRO", "QLD", "TLT", "TQQQ", "IEF", "QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "GLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 10, 'lookback': 504, 'q': 0.75, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO']}, {'family': 'vix_term_structure', 'symbols': ['^VIX', '^VIX3M', 'QLD', 'TLT', 'SPY'], 'params': {'n': 20, 'threshold': 1.0, 'risk_on': ['QLD'], 'risk_off': ['TLT']}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'TLT']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'GLD', 'SPY'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['GLD'], 'top_k': 4, 'protection': 0, 'n': 158}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'GLD']}], 'risk_parity': False}
    overlays = []
