"""Backlog idea #108949 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: auto57440_correlation_regime; g_lead_xlu_20_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 108949
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: auto57440_correlation_regime; g_lead_xlu_20_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "TQQQ", "TLT", "IEF"]
    trade_symbols = ["TQQQ", "TLT", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'TQQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 13, 'lookback': 32, 'q': 0.9, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'lead_lag', 'symbols': ['XLU', 'TQQQ', 'IEF'], 'params': {'leader': 'XLU', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': True}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
