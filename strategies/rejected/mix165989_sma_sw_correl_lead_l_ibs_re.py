"""Backlog idea #165989 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp9_sma_switch_102292; sp1_correlation_regime_29410; sp1_lead_lag_21755; sp1_ibs_reversion_21425.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 165989
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp9_sma_switch_102292; sp1_correlation_regime_29410; sp1_lead_lag_21755; sp1_ibs_reversion_21425."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "GLD", "SHY", "QLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "HYG", "IEF", "SPY", "TLT"]
    trade_symbols = ["QQQ", "SHY", "TQQQ", "GLD", "TLT"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'GLD', 'SHY', 'QLD'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['QQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 10, 'lookback': 126, 'q': 0.7, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'TQQQ', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
