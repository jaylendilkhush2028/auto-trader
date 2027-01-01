"""Backlog idea #430059 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_lead_xly_20_upro_ief; ix371190_correlation_regime; ix372976_oil_shock_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430059
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_lead_xly_20_upro_ief; ix371190_correlation_regime; ix372976_oil_shock_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLY", "UPRO", "IEF", "XLK", "XLF", "XLE", "XLV", "XLP", "XLI", "XLU", "XLB", "QLD", "SPY", "USO"]
    trade_symbols = ["UPRO", "IEF", "SPY", "QLD", "XLU"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XLY', 'UPRO', 'IEF'], 'params': {'leader': 'XLY', 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'UPRO', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'cash', 'n': 10, 'lookback': 202, 'q': 0.99, 'trend': 105, 'freq': 'W'}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY']}, {'family': 'oil_shock_regime', 'symbols': ['USO', 'QLD', 'XLU'], 'params': {'oil': 'USO', 'risk_on': 'QLD', 'risk_off': 'XLU', 'n': 5, 'skip': 0, 'signal': 'pct', 'thr': 0.2, 'lookback': 403, 'scale': False, 'trend': 100, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['QLD', 'XLU']}], 'risk_parity': True}
    overlays = []
