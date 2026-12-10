"""Backlog idea #112448 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_correlation_regime_27967; sp9_vol_of_vol_regime_106565; sp1_ibs_reversion_19604.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 112448
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_correlation_regime_27967; sp9_vol_of_vol_regime_106565; sp1_ibs_reversion_19604."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "SHY", "SPY", "SSO", "TLT"]
    trade_symbols = ["TQQQ", "SHY", "SSO", "TLT"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 10, 'lookback': 252, 'q': 0.7, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'vol_of_vol_regime', 'symbols': ['SPY', 'SSO', 'TLT'], 'params': {'gauge': 'SPY', 'risk_on': 'SSO', 'risk_off': 'TLT', 'vol_n': 10, 'vv_n': 126, 'kind': 'cv', 'lookback': 756, 'q': 0.85, 'mode': 'rising', 'target': 1.5, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SSO', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
