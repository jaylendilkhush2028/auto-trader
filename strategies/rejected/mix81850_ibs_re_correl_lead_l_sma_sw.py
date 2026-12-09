"""Backlog idea #81850 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_20228; sp1_correlation_regime_29456; sp1_lead_lag_24078; sp6_sma_switch_62211.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 81850
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_20228; sp1_correlation_regime_29456; sp1_lead_lag_24078; sp6_sma_switch_62211."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "TLT", "HYG", "QQQ", "SHY", "SPY", "SMH", "TQQQ", "IEF"]
    trade_symbols = ["QLD", "SSO", "TLT", "TQQQ", "SHY", "XLK"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.2, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'TLT', 'n': 10, 'lookback': 126, 'q': 0.75, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SSO', 'TLT']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'SMH', 'QLD', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'SPY', 'IEF', 'XLK', 'SHY'], 'params': {'on': 'QQQ', 'n': 188, 'risk_on': ['XLK'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['XLK', 'SHY']}], 'risk_parity': False}
    overlays = []
