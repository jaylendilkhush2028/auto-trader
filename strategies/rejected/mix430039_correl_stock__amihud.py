"""Backlog idea #430039 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix374665_correlation_regime; ix373016_stock_bond_corr_regime; ix371206_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430039
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix374665_correlation_regime; ix373016_stock_bond_corr_regime; ix371206_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SHY", "GLD", "IEF", "TQQQ", "TLT", "QLD", "IWM", "UPRO"]
    trade_symbols = ["TQQQ", "TLT", "XLK", "IEF", "QLD", "SHY"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'GLD', 'IEF', 'TQQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 10, 'lookback': 403, 'q': 0.85, 'trend': 100, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'IEF', 'QLD'], 'params': {'eq': 'QLD', 'bond': 'IEF', 'n': 9, 'trend': 90}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'GLD', 'QLD', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'QLD', 'risk_off': 'SHY', 'n': 5, 'lookback': 76, 'q': 0.9, 'mode': 'avoid', 'trend': 200, 'freq': 'D'}, 'overlays': ['atr_size'], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': True}
    overlays = []
