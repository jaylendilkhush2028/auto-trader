"""Backlog idea #100648 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: auto57587_lead_lag; sp8_stock_bond_corr_regime_89426; g_band_tqqq_200_0p05; sp1_ibs_reversion_19699.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 100648
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: auto57587_lead_lag; sp8_stock_bond_corr_regime_89426; g_band_tqqq_200_0p05; sp1_ibs_reversion_19699."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "SHY", "IEF", "TQQQ", "GLD", "TLT", "SPY", "SMH"]
    trade_symbols = ["TQQQ", "SHY", "SMH", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'IEF', 'TQQQ', 'GLD'], 'params': {'leader': 'HYG', 'n': 10, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['breakeven'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'SMH', 'SHY'], 'params': {'eq': 'SMH', 'bond': 'TLT', 'n': 5, 'trend': 224}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'TLT']}, {'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.05}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.158, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
