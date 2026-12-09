"""Backlog idea #76217 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_23087; sp1_correlation_regime_29887; sp1_ibs_reversion_21134; sp6_sma_switch_61372.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 76217
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_23087; sp1_correlation_regime_29887; sp1_ibs_reversion_21134; sp6_sma_switch_61372."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "SHY", "SPY", "TLT", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "SSO", "GLD"]
    trade_symbols = ["TQQQ", "TLT", "UPRO", "SHY", "QQQ", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'TLT', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'SHY', 'n': 15, 'lookback': 504, 'q': 0.85, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['QQQ', 'SSO', 'SHY', 'GLD'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['vol_target'], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
