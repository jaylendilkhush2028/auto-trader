"""Backlog idea #74988 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: auto57464_anchor_52w; sp1_correlation_regime_29716; sp1_ibs_reversion_19744; sp1_lead_lag_22486.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 74988
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: auto57464_anchor_52w; sp1_correlation_regime_29716; sp1_ibs_reversion_19744; sp1_lead_lag_22486."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "TQQQ", "GLD", "SPY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TLT", "QLD", "LQD", "QQQ", "SHY"]
    trade_symbols = ["TQQQ", "GLD", "TLT", "QLD", "SHY"]
    params = {'parts': [{'family': 'anchor_52w', 'symbols': ['IWM', 'TQQQ', 'GLD', 'SPY'], 'params': {'anchor': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'window': 189, 'hist': 756, 'beta': 0.75, 'mode': 'level', 'freq': 'D', 'thr': 0.48, 'q': 0.75}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 15, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.175, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'SPY', 'XLK', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 316, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
