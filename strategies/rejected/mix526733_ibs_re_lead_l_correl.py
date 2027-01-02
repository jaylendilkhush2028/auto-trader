"""Backlog idea #526733 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp25_ibs_reversion_513616; g_lead_dbc_20_tqqq_shy; evo505977_evo493729_auto486348_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 526733
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp25_ibs_reversion_513616; g_lead_dbc_20_tqqq_shy; evo505977_evo493729_auto486348_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "DBC", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "GLD", "SPY"]
    trade_symbols = ["TQQQ", "SHY", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['DBC', 'TQQQ', 'SHY'], 'params': {'leader': 'DBC', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': True}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 14, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
