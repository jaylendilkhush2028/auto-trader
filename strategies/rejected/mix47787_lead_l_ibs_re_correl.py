"""Backlog idea #47787 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_24370; auto14104_ibs_reversion; sp1_correlation_regime_28080.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47787
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_24370; auto14104_ibs_reversion; sp1_correlation_regime_28080."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "SHY", "TLT", "IEF", "SMH", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO"]
    trade_symbols = ["QQQ", "IEF", "SMH", "UPRO"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'TLT', 'IEF'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.3, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 42, 'lookback': 126, 'q': 0.9, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': False}
    overlays = []
