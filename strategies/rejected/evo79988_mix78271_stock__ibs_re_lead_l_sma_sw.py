"""Backlog idea #79988 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp2_stock_bond_corr_regime_32974; sp1_ibs_reversion_20237; sp1_lead_lag_24277; sp6_sma_switch_61699 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 79988
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp2_stock_bond_corr_regime_32974; sp1_ibs_reversion_20237; sp1_lead_lag_24277; sp6_sma_switch_61699 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "SPY", "TQQQ", "HYG", "IEF", "QLD", "GLD"]
    trade_symbols = ["XLK", "TLT", "SPY", "TQQQ", "IEF", "QLD", "GLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 5, 'trend': 225}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'sma_switch', 'symbols': ['SPY', 'QLD', 'GLD'], 'params': {'on': 'SPY', 'n': 105, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': False}
    overlays = ['crash_vol']
