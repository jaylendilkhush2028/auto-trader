"""Backlog idea #436463 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp23_carry_unwind_regime_432795; sp23_correlation_regime_432116; g_lead_lqd_20_upro_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 436463
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp23_carry_unwind_regime_432795; sp23_correlation_regime_432116; g_lead_lqd_20_upro_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["FXY", "FXC", "QQQ", "TLT", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "GLD", "QLD", "LQD", "UPRO", "IEF"]
    trade_symbols = ["QQQ", "TLT", "QLD", "GLD", "UPRO", "IEF"]
    params = {'parts': [{'family': 'carry_unwind_regime', 'symbols': ['FXY', 'FXC', 'QQQ', 'TLT'], 'params': {'funding': 'FXY', 'target': 'FXC', 'n': 21, 'vol_n': 252, 'enter': 1.0, 'exit': 0.0, 'risk_on': 'QQQ', 'risk_off': 'TLT', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'GLD', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 12, 'lookback': 605, 'q': 0.8, 'trend': 160, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'UPRO', 'IEF'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': False}
    overlays = []
