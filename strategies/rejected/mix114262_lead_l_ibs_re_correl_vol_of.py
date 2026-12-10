"""Backlog idea #114262 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: auto57623_lead_lag; sp1_ibs_reversion_19133; sp2_correlation_regime_35821; sp9_vol_of_vol_regime_106688.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 114262
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: auto57623_lead_lag; sp1_ibs_reversion_19133; sp2_correlation_regime_35821; sp9_vol_of_vol_regime_106688."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "SPY", "TQQQ", "TLT", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY", "IWM"]
    trade_symbols = ["TQQQ", "TLT", "SHY", "SPY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TQQQ', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.99}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SHY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 9, 'lookback': 126, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'vol_of_vol_regime', 'symbols': ['IWM', 'SPY'], 'params': {'gauge': 'IWM', 'risk_on': 'SPY', 'risk_off': 'cash', 'vol_n': 10, 'vv_n': 21, 'kind': 'dlog', 'lookback': 756, 'q': 0.9, 'mode': 'switch', 'target': 1.5, 'trend': 50, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SPY']}], 'risk_parity': False}
    overlays = []
