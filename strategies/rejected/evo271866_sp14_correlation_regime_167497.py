"""Backlog idea #271866 (blend). Generated from research/backlog.jsonl.

correlation_regime | sprint 14 (correlation_regime) variation: q 0.9 -> 0.99; q 0.99 -> 0.792; trend 188 -> 150 | mutation: blend with mix161360_ibs_re_correl_lead_l (equal weight).
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 271866
    family = "blend"
    description = "correlation_regime | sprint 14 (correlation_regime) variation: q 0.9 -> 0.99; q 0.99 -> 0.792; trend 188 -> 150 | mutation: blend with mix161360_ibs_re_correl_lead_l (equal weight)."
    source = "Sprint 14 variation of tested idea lap_65ca0b992ca6_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SMH", "SHY", "SSO", "SPY", "TQQQ", "QQQ", "IEF", "HYG", "GLD"]
    trade_symbols = ["SSO", "SHY", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SMH', 'SHY', 'SSO', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'SHY', 'n': 12, 'lookback': 126, 'q': 0.792, 'trend': 150, 'freq': 'W'}, 'overlays': ['scale_out', 'crash_vol'], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 100, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
