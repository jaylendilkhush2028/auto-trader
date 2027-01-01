"""Backlog idea #436333 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp23_stock_bond_corr_regime_431970; sp10_ibs_reversion_115959; ix371203_lead_lag | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 436333
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp23_stock_bond_corr_regime_431970; sp10_ibs_reversion_115959; ix371203_lead_lag | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "SPY", "SSO", "SMH", "XLK", "TQQQ", "SHY", "LQD"]
    trade_symbols = ["TQQQ", "SHY", "SMH", "TLT"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO', 'SMH', 'XLK', 'TQQQ', 'SHY'], 'params': {'eq': 'TQQQ', 'bond': 'SHY', 'n': 13, 'trend': 125}, 'overlays': ['scale_out'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'SPY', 'XLK', 'SMH'], 'params': {'leader': 'LQD', 'n': 64, 'risk_on': ['SMH'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'TLT']}], 'risk_parity': False}
    overlays = ['crash_vol']
