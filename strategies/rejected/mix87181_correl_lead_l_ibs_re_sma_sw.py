"""Backlog idea #87181 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_correlation_regime_28202; ix86435_lead_lag; sp1_ibs_reversion_19624; sp6_sma_switch_62668.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 87181
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_correlation_regime_28202; ix86435_lead_lag; sp1_ibs_reversion_19624; sp6_sma_switch_62668."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "IEF", "HYG", "QQQ", "SPY", "SHY", "GLD"]
    trade_symbols = ["TQQQ", "IEF", "QQQ", "GLD", "SHY"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 15, 'lookback': 126, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'SHY', 'GLD'], 'params': {'leader': 'HYG', 'n': 45, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'GLD', 'XLK', 'SPY', 'SHY'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
