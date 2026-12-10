"""Backlog idea #187826 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp9_amihud_regime_106038; sp4_lead_lag_43963; sp1_ibs_reversion_19284; sp5_correlation_regime_50134.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 187826
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp9_amihud_regime_106038; sp4_lead_lag_43963; sp1_ibs_reversion_19284; sp5_correlation_regime_50134."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QLD", "GLD", "QQQ", "HYG", "SHY", "TLT", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["QQQ", "GLD", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['SPY', 'QLD', 'GLD', 'QQQ'], 'params': {'gauge': 'SPY', 'risk_on': 'QQQ', 'risk_off': 'GLD', 'n': 21, 'lookback': 81, 'q': 0.85, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 2}, 'overlays': ['atr_size'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'TLT', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 94, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 10, 'lookback': 63, 'q': 0.7, 'trend': 188, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
