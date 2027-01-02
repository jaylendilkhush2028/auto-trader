"""Backlog idea #525043 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_lead_xly_63_tqqq_ief; sp25_ibs_reversion_513113; evo505975_evo493729_auto486348_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 525043
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_lead_xly_63_tqqq_ief; sp25_ibs_reversion_513113; evo505975_evo493729_auto486348_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLY", "TQQQ", "IEF", "XLK", "XLF", "XLE", "XLV", "XLP", "XLI", "XLU", "XLB", "QQQ", "GLD", "SPY"]
    trade_symbols = ["TQQQ", "IEF", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XLY', 'TQQQ', 'IEF'], 'params': {'leader': 'XLY', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.64, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol', 'market_trend'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
