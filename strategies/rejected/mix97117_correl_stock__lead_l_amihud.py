"""Backlog idea #97117 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_correlation_regime_29581; sp8_stock_bond_corr_regime_88959; sp1_lead_lag_24046; sp6_amihud_regime_67310.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 97117
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_correlation_regime_29581; sp8_stock_bond_corr_regime_88959; sp1_lead_lag_24046; sp6_amihud_regime_67310."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "TLT", "SPY", "SMH", "IEF", "LQD", "QQQ", "SHY", "TQQQ", "IWM", "DIA"]
    trade_symbols = ["UPRO", "TLT", "SMH", "IEF", "TQQQ"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'TLT', 'n': 10, 'lookback': 126, 'q': 0.9, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'SMH', 'IEF'], 'params': {'eq': 'SMH', 'bond': 'IEF', 'n': 32, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'TLT', 'TQQQ', 'SPY'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'TQQQ', 'DIA', 'UPRO'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 21, 'lookback': 353, 'q': 0.9, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['UPRO']}], 'risk_parity': False}
    overlays = []
