"""Backlog idea #85279 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp1_correlation_regime_28940; sp1_ibs_reversion_18827; sp1_lead_lag_22938; sp2_anchor_52w_38278 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 85279
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp1_correlation_regime_28940; sp1_ibs_reversion_18827; sp1_lead_lag_22938; sp2_anchor_52w_38278 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "TLT", "HYG", "IEF", "TQQQ", "SPY", "QQQ", "GLD"]
    trade_symbols = ["UPRO", "TLT", "TQQQ", "IEF", "XLK", "GLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'TLT', 'n': 21, 'lookback': 504, 'q': 0.75, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.105, 'exit': 0.693, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'TQQQ', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['breakeven', 'crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'anchor_52w', 'symbols': ['QQQ', 'XLK', 'GLD'], 'params': {'anchor': 'QQQ', 'risk_on': 'XLK', 'risk_off': 'GLD', 'window': 378, 'hist': 756, 'beta': 0.0, 'mode': 'level', 'freq': 'W', 'thr': 0.85}, 'overlays': [], 'trade_symbols': ['XLK', 'GLD']}], 'risk_parity': True}
    overlays = ['crash_vol']
