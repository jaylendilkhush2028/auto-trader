"""Backlog idea #434746 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp23_stock_bond_corr_regime_431863; ix374771_correlation_regime; ix374716_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 434746
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp23_stock_bond_corr_regime_431863; ix374771_correlation_regime; ix374716_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "SPY", "SSO", "UPRO", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "SHY"]
    trade_symbols = ["UPRO", "TLT", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO', 'UPRO'], 'params': {'eq': 'UPRO', 'bond': 'TLT', 'n': 4, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 21, 'lookback': 504, 'q': 0.99, 'trend': 0, 'freq': 'D'}, 'overlays': ['scale_out'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'amihud_regime', 'symbols': ['QQQ', 'TQQQ', 'TLT', 'SHY'], 'params': {'gauge': 'QQQ', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 8, 'lookback': 756, 'q': 0.95, 'mode': 'rebound', 'trend': 250, 'freq': 'W', 'fast': 2}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
