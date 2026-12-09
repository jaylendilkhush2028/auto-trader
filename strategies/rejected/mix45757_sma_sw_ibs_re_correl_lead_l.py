"""Backlog idea #45757 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp3_sma_switch_42309; sp1_ibs_reversion_19085; sp1_correlation_regime_28249; sp1_lead_lag_22792.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45757
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp3_sma_switch_42309; sp1_ibs_reversion_19085; sp1_correlation_regime_28249; sp1_lead_lag_22792."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "XLK", "GLD", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "IEF", "LQD", "SHY", "SPY", "TQQQ"]
    trade_symbols = ["XLK", "GLD", "QQQ", "QLD", "IEF", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'XLK', 'GLD'], 'params': {'on': 'QQQ', 'n': 105, 'risk_on': ['XLK'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['XLK', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'exit': 0.96}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'IEF', 'n': 10, 'lookback': 504, 'q': 0.9, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'SHY', 'SPY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 101, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
