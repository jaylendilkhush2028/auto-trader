"""Backlog idea #78338 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp2_stock_bond_corr_regime_33806; sp1_correlation_regime_27844; auto57390_ibs_reversion; ix77770_volume_reversal.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 78338
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp2_stock_bond_corr_regime_33806; sp1_correlation_regime_27844; auto57390_ibs_reversion; ix77770_volume_reversal."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "TQQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY", "DIA", "SPY"]
    trade_symbols = ["XLK", "TLT", "TQQQ", "SHY", "XLY"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 4, 'trend': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 63, 'lookback': 126, 'q': 0.85, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.1, 'exit': 0.99, 'max_hold': 7, 'trend': 0}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'volume_reversal', 'symbols': ['DIA', 'SPY', 'XLY'], 'params': {'gauge': 'DIA', 'risk_on': 'XLY', 'risk_off': 'cash', 'k': 10, 'vol_n': 20, 'hi': 1.3, 'lo': 0.7, 'move': 0.01, 'mode': 'filter', 'hold': 1, 'trend': 120, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['XLY']}], 'risk_parity': True}
    overlays = []
