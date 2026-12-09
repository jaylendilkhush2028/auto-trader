"""Backlog idea #30172 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_lrs_spy_200_tqqq_gld; sp1_lead_lag_22354; auto14112_stock_bond_corr_regime; sp1_ibs_reversion_20737.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30172
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_lrs_spy_200_tqqq_gld; sp1_lead_lag_22354; auto14112_stock_bond_corr_regime; sp1_ibs_reversion_20737."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "TQQQ", "GLD", "EEM", "QQQ", "SHY", "TLT", "SMH"]
    trade_symbols = ["TQQQ", "GLD", "SMH", "QQQ", "TLT"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['SPY', 'TQQQ', 'GLD'], 'params': {'on': 'SPY', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['EEM', 'QQQ', 'SHY', 'TLT', 'GLD', 'SPY', 'SMH'], 'params': {'leader': 'EEM', 'n': 126, 'risk_on': ['SMH'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'GLD']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SMH'], 'params': {'eq': 'SMH', 'bond': 'TLT', 'n': 33, 'trend': 100}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.113, 'exit': 0.8, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
