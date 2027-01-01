"""Backlog idea #436423 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp23_correlation_regime_432165; sp23_carry_unwind_regime_432877; sp23_stock_bond_corr_regime_431683.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 436423
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp23_correlation_regime_432165; sp23_carry_unwind_regime_432877; sp23_stock_bond_corr_regime_431683."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TLT", "IEF", "SHY", "TQQQ", "FXF", "FXB", "GLD", "QLD"]
    trade_symbols = ["TQQQ", "SHY", "SPY", "GLD", "QLD", "TLT"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'TLT', 'IEF', 'SHY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 5, 'lookback': 126, 'q': 0.75, 'trend': 200, 'freq': 'W'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'carry_unwind_regime', 'symbols': ['FXF', 'FXB', 'SPY', 'GLD'], 'params': {'funding': 'FXF', 'target': 'FXB', 'n': 63, 'vol_n': 63, 'enter': 0.75, 'exit': 0.0, 'risk_on': 'SPY', 'risk_off': 'GLD', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SPY', 'GLD']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'QLD'], 'params': {'eq': 'QLD', 'bond': 'TLT', 'n': 8, 'trend': 200}, 'overlays': [], 'trade_symbols': ['QLD', 'TLT']}], 'risk_parity': True}
    overlays = []
