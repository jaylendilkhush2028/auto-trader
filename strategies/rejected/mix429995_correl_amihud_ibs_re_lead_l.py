"""Backlog idea #429995 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: ix371225_correlation_regime; ix371206_amihud_regime; ix371212_ibs_reversion; ix372900_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 429995
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: ix371225_correlation_regime; ix371206_amihud_regime; ix371212_ibs_reversion; ix372900_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SPY", "IWM", "UPRO", "GLD", "QLD", "SHY", "LQD", "IEF", "DIA", "TQQQ", "TLT"]
    trade_symbols = ["QQQ", "QLD", "SHY", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'cash', 'n': 12, 'lookback': 353, 'q': 0.875, 'trend': 225, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'GLD', 'QLD', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'QLD', 'risk_off': 'SHY', 'n': 5, 'lookback': 76, 'q': 0.9, 'mode': 'avoid', 'trend': 200, 'freq': 'D'}, 'overlays': ['atr_size'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.3, 'exit': 0.42, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'IEF', 'SHY', 'DIA', 'TQQQ', 'TLT'], 'params': {'leader': 'LQD', 'n': 202, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
