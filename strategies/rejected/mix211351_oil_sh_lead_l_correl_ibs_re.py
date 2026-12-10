"""Backlog idea #211351 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp17_oil_shock_regime_204759; auto57570_lead_lag; sp2_correlation_regime_34634; sp1_ibs_reversion_19284.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 211351
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp17_oil_shock_regime_204759; auto57570_lead_lag; sp2_correlation_regime_34634; sp1_ibs_reversion_19284."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["USO", "QQQ", "XLP", "HYG", "XLK", "IEF", "SPY", "TQQQ", "XLF", "XLE", "XLV", "XLY", "XLI", "XLU", "XLB", "DIA", "IWM"]
    trade_symbols = ["QQQ", "XLP", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'oil_shock_regime', 'symbols': ['USO', 'QQQ', 'XLP'], 'params': {'oil': 'USO', 'risk_on': 'QQQ', 'risk_off': 'XLP', 'n': 10, 'skip': 0, 'signal': 'pct', 'thr': 0.2, 'lookback': 756, 'scale': True, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QQQ', 'XLP']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'DIA', 'IWM', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 126, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
