"""Backlog idea #271972 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo49447_sp4_ibs_reversion_43738 and sp14_correlation_regime_167645 | network link: their monthly returns correlate +0.30, estimated blend Sharpe 2.20.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 271972
    family = "blend"
    description = "Equal-risk blend of evo49447_sp4_ibs_reversion_43738 and sp14_correlation_regime_167645 | network link: their monthly returns correlate +0.30, estimated blend Sharpe 2.20."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["TQQQ", "SPY", "HYG", "XLK", "IEF", "SHY", "QQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TLT", "SSO", "GLD"]
    trade_symbols = ["TQQQ", "QQQ", "IEF", "XLK", "SSO"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.125, 'exit': 0.96, 'max_hold': 5, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SHY', 'QQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'TLT', 'SSO', 'GLD', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'IEF', 'n': 15, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': ['scale_out', 'crash_vol'], 'trade_symbols': ['SSO', 'IEF']}], 'risk_parity': True}
    overlays = []
