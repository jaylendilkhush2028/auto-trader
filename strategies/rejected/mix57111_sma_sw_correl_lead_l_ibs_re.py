"""Backlog idea #57111 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp3_sma_switch_42416; sp1_correlation_regime_29719; sp1_lead_lag_22720; sp1_ibs_reversion_20475.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57111
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp3_sma_switch_42416; sp1_correlation_regime_29719; sp1_lead_lag_22720; sp1_ibs_reversion_20475."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TQQQ", "GLD", "XLK", "SPY", "QLD", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TLT", "XHB", "SHY"]
    trade_symbols = ["QLD", "GLD", "TQQQ", "TLT", "SHY"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'GLD', 'XLK', 'SPY', 'QLD'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 63, 'lookback': 126, 'q': 0.9, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'lead_lag', 'symbols': ['XHB', 'XLK', 'SHY', 'TQQQ'], 'params': {'leader': 'XHB', 'n': 202, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.7, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
