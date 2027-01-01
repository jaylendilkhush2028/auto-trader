"""Backlog idea #431902 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: ix376539_correlation_regime; ix374711_drawdown_control; ix378212_ibs_reversion; ix374753_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431902
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: ix376539_correlation_regime; ix374711_drawdown_control; ix378212_ibs_reversion; ix374753_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "GLD", "TLT", "QLD", "TQQQ", "LQD", "QQQ", "SHY", "IEF", "SSO"]
    trade_symbols = ["QLD", "TLT", "XLK", "TQQQ", "SSO", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'GLD', 'TLT', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'TLT', 'n': 24, 'lookback': 504, 'q': 0.75, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD', 'TLT']}, {'family': 'drawdown_control', 'symbols': ['XLK'], 'params': {'max_dd': 0.15, 'reentry': 50, 'n': 403}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'IEF', 'SPY', 'SSO'], 'params': {'leader': 'LQD', 'n': 248, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['SSO', 'IEF']}], 'risk_parity': False}
    overlays = []
