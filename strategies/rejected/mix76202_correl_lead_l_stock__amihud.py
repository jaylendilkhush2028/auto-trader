"""Backlog idea #76202 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp2_correlation_regime_34897; sp1_lead_lag_23656; sp2_stock_bond_corr_regime_32766; sp6_amihud_regime_68439.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 76202
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp2_correlation_regime_34897; sp1_lead_lag_23656; sp2_stock_bond_corr_regime_32766; sp6_amihud_regime_68439."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SHY", "UPRO", "LQD", "SPY", "GLD", "IEF", "QLD", "TLT", "TQQQ", "IWM"]
    trade_symbols = ["UPRO", "SHY", "GLD", "QQQ", "TLT", "TQQQ"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'SHY', 'n': 8, 'lookback': 252, 'q': 0.8, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'SPY', 'UPRO', 'GLD'], 'params': {'leader': 'LQD', 'n': 198, 'risk_on': ['UPRO'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'QLD', 'SPY', 'TLT', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 4, 'trend': 300}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT', 'TQQQ']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'QQQ', 'IEF', 'SPY', 'TQQQ', 'GLD'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 63, 'lookback': 252, 'q': 0.85, 'mode': 'avoid', 'trend': 200, 'freq': 'W'}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
