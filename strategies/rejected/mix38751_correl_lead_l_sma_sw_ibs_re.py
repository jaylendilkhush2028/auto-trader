"""Backlog idea #38751 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp1_correlation_regime_28727; sp1_lead_lag_22874; auto14283_sma_switch; sp1_ibs_reversion_20684.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38751
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp1_correlation_regime_28727; sp1_lead_lag_22874; auto14283_sma_switch; sp1_ibs_reversion_20684."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "IEF", "LQD", "QQQ", "SHY", "SPY", "UPRO", "GLD"]
    trade_symbols = ["QLD", "IEF", "QQQ", "SHY", "UPRO", "GLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'IEF', 'n': 15, 'lookback': 126, 'q': 0.7, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 101, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'sma_switch', 'symbols': ['SPY', 'UPRO', 'GLD'], 'params': {'on': 'SPY', 'n': 200, 'risk_on': ['UPRO'], 'risk_off': ['GLD']}, 'overlays': ['market_trend'], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
