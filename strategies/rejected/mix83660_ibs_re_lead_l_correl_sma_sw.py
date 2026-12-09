"""Backlog idea #83660 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_20557; sp1_lead_lag_22976; auto57564_correlation_regime; sp6_sma_switch_62425.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 83660
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_20557; sp1_lead_lag_22976; auto57564_correlation_regime; sp6_sma_switch_62425."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "HYG", "QQQ", "IEF", "SPY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TLT", "GLD", "SSO"]
    trade_symbols = ["TQQQ", "IEF", "TLT", "SSO", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 4, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 56, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 24, 'lookback': 504, 'q': 0.99, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'GLD', 'SPY', 'SSO'], 'params': {'on': 'QQQ', 'n': 105, 'risk_on': ['SSO'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['SSO', 'GLD']}], 'risk_parity': False}
    overlays = []
