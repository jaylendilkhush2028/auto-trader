"""Backlog idea #535557 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp25_amihud_regime_516401; sp25_ibs_reversion_513113; evo505977_evo493729_auto486348_correlation_regime; sp25_lead_lag_515079.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 535557
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp25_amihud_regime_516401; sp25_ibs_reversion_513113; evo505977_evo493729_auto486348_correlation_regime; sp25_lead_lag_515079."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SPY", "GLD", "TLT", "SSO", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "LQD"]
    trade_symbols = ["SSO", "TLT", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SPY', 'GLD', 'TLT', 'SSO'], 'params': {'gauge': 'IWM', 'risk_on': 'SSO', 'risk_off': 'TLT', 'n': 5, 'lookback': 504, 'q': 0.8, 'mode': 'rebound', 'trend': 0, 'freq': 'D', 'fast': 3}, 'overlays': [], 'trade_symbols': ['SSO', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.64, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 14, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'GLD', 'IEF', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': True}
    overlays = []
