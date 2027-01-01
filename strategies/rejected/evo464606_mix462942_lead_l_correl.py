"""Backlog idea #464606 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_lead_lqd_63_tqqq_shy; evo461062_ix429360_correlation_regime | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 464606
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_lead_lqd_63_tqqq_shy; evo461062_ix429360_correlation_regime | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "TQQQ", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "SPY"]
    trade_symbols = ["TQQQ", "SHY", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = ['crash_vol']
