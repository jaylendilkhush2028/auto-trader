"""Backlog idea #523284 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp25_absorption_regime_517395; g_lead_lqd_63_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 523284
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp25_absorption_regime_517395; g_lead_lqd_63_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "LQD", "TQQQ", "SHY"]
    trade_symbols = ["UPRO", "XLP", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'absorption_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'n': 126, 'top': 1, 'fast': 15, 'slow': 126, 'enter': 1.0, 'exit': -0.5, 'risk_on': 'UPRO', 'risk_off': 'XLP', 'trend': 200, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['UPRO', 'XLP']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
