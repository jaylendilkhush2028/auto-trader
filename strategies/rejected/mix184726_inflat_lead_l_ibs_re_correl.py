"""Backlog idea #184726 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp15_inflation_surge_regime_179516; auto57782_lead_lag; sp1_ibs_reversion_19255; sp8_correlation_regime_90692.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 184726
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp15_inflation_surge_regime_179516; auto57782_lead_lag; sp1_ibs_reversion_19255; sp8_correlation_regime_90692."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TIP", "IEF", "DBC", "SPY", "SHY", "HYG", "QQQ", "TLT", "UPRO", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "GLD", "DIA"]
    trade_symbols = ["SPY", "SHY", "TQQQ", "TLT", "UPRO", "GLD"]
    params = {'parts': [{'family': 'inflation_surge_regime', 'symbols': ['TIP', 'IEF', 'DBC', 'SPY', 'SHY'], 'params': {'gauge': 'both', 'growth': 'SPY', 'hedge': 'SHY', 'n': 252, 'signal': 'pct', 'thr': 0.3, 'lookback': 252, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SPY', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'TLT', 'UPRO', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'UPRO', 'GLD', 'DIA'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 12, 'lookback': 252, 'q': 0.8, 'trend': 250, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}], 'risk_parity': False}
    overlays = []
