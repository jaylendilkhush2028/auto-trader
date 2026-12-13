"""Backlog idea #268739 (blend). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 14 (volatility_regime) variation: n 9 -> 11; trend 200 -> 300; trend 300 -> 210 | mutation: blend with mix161360_ibs_re_correl_lead_l (equal weight).
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 268739
    family = "blend"
    description = "stock_bond_corr_regime | sprint 14 (volatility_regime) variation: n 9 -> 11; trend 200 -> 300; trend 300 -> 210 | mutation: blend with mix161360_ibs_re_correl_lead_l (equal weight)."
    source = "Sprint 14 variation of tested idea lap_ed4956f761ec_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "TQQQ", "SPY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "HYG", "GLD"]
    trade_symbols = ["QQQ", "TLT", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'TQQQ', 'SPY'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 11, 'trend': 210}, 'overlays': ['crash_vol', 'scale_out'], 'trade_symbols': ['QQQ', 'TLT', 'TQQQ']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 100, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
