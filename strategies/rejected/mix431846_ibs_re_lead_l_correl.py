"""Backlog idea #431846 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix378220_ibs_reversion; ix378224_lead_lag; ix374611_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431846
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix378220_ibs_reversion; ix378224_lead_lag; ix374611_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "LQD", "QQQ", "TLT", "SHY", "IEF", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "QLD"]
    trade_symbols = ["SMH", "TQQQ", "IEF", "QLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.135, 'exit': 0.7, 'max_hold': 20, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'IEF', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 110, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'SPY', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'cash', 'n': 13, 'lookback': 1361, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': ['scale_out'], 'trade_symbols': ['QLD']}], 'risk_parity': True}
    overlays = []
