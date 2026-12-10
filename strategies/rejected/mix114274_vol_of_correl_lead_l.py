"""Backlog idea #114274 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp9_vol_of_vol_regime_106710; sp8_correlation_regime_90311; sp1_lead_lag_22471.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 114274
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp9_vol_of_vol_regime_106710; sp8_correlation_regime_90311; sp1_lead_lag_22471."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "SMH", "TLT", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "DIA", "TQQQ", "LQD", "QQQ", "SHY"]
    trade_symbols = ["SMH", "TLT", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'vol_of_vol_regime', 'symbols': ['SPY', 'SMH', 'TLT'], 'params': {'gauge': 'SPY', 'risk_on': 'SMH', 'risk_off': 'TLT', 'vol_n': 10, 'vv_n': 63, 'kind': 'cv', 'lookback': 1260, 'q': 0.6, 'mode': 'switch', 'target': 1.25, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO', 'DIA', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 126, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 101, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
