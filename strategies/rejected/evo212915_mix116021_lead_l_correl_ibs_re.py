"""Backlog idea #212915 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_24077; sp2_correlation_regime_35426; sp1_ibs_reversion_19133 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 212915
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_24077; sp2_correlation_regime_35426; sp1_ibs_reversion_19133 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "SHY", "SPY", "GLD", "TQQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SSO"]
    trade_symbols = ["TQQQ", "GLD", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'SPY', 'GLD', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'SSO', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 15, 'lookback': 504, 'q': 0.85, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.99}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['crash_vol']
