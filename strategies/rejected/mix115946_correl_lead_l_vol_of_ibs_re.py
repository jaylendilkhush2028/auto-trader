"""Backlog idea #115946 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: ix77728_correlation_regime; sp1_lead_lag_24046; sp9_vol_of_vol_regime_106960; sp1_ibs_reversion_20910.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 115946
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: ix77728_correlation_regime; sp1_lead_lag_24046; sp9_vol_of_vol_regime_106960; sp1_ibs_reversion_20910."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "QQQ", "TQQQ", "LQD", "SHY", "TLT"]
    trade_symbols = ["TQQQ", "TLT", "XLK"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'QQQ', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 12, 'lookback': 302, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'TLT', 'TQQQ', 'SPY'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'vol_of_vol_regime', 'symbols': ['SPY', 'XLK'], 'params': {'gauge': 'SPY', 'risk_on': 'XLK', 'risk_off': 'cash', 'vol_n': 21, 'vv_n': 21, 'kind': 'dlog', 'lookback': 504, 'q': 0.9, 'mode': 'switch', 'target': 1.25, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['XLK']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'exit': 0.64}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
