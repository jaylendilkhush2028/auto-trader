"""Backlog idea #306536 (blend). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 17 (volatility_regime) variation: SSO -> XLY; trend 200 -> 300; XLY -> QQQ | mutation: blend with mix161360_ibs_re_correl_lead_l (equal weight).
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 306536
    family = "blend"
    description = "stock_bond_corr_regime | sprint 17 (volatility_regime) variation: SSO -> XLY; trend 200 -> 300; XLY -> QQQ | mutation: blend with mix161360_ibs_re_correl_lead_l (equal weight)."
    source = "Sprint 17 variation of tested idea lap_d9ef636fb852_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["QQQ", "TLT", "SPY", "SSO", "XLY", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLP", "XLI", "XLU", "XLB", "IEF", "HYG", "GLD"]
    trade_symbols = ["QQQ", "TLT", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO', 'XLY'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 12, 'trend': 300}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 100, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
