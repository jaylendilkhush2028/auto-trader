"""Backlog idea #30137 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_21613; sp1_ibs_reversion_20335; sp1_correlation_regime_29896; auto14268_sma_switch.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30137
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_21613; sp1_ibs_reversion_20335; sp1_correlation_regime_29896; auto14268_sma_switch."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "XLK", "SHY", "SPY", "UPRO", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "QLD", "GLD"]
    trade_symbols = ["XLK", "SHY", "UPRO", "QQQ", "IEF", "QLD", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'SHY', 'SPY'], 'params': {'leader': 'LQD', 'n': 158, 'risk_on': ['XLK'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['XLK', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'IEF', 'n': 10, 'lookback': 756, 'q': 0.6, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'QLD', 'GLD'], 'params': {'on': 'QQQ', 'n': 140, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': False}
    overlays = []
