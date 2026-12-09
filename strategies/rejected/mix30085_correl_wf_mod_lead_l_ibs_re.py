"""Backlog idea #30085 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_correlation_regime_27657; sp1_wf_model_27318; sp1_lead_lag_22074; sp1_ibs_reversion_18969.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30085
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_correlation_regime_27657; sp1_wf_model_27318; sp1_lead_lag_22074; sp1_ibs_reversion_18969."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "TLT", "HYG", "QQQ", "IEF", "SSO", "SPY", "TQQQ"]
    trade_symbols = ["QLD", "TLT", "XLK", "SSO", "IEF", "TQQQ"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'TLT', 'n': 42, 'lookback': 252, 'q': 0.9, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'TLT']}, {'family': 'wf_model', 'symbols': ['XLK'], 'params': {'model': 'knn', 'thr': 0.275}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SSO', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly', 'market_trend'], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.2, 'exit': 0.99, 'max_hold': 4, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}], 'risk_parity': False}
    overlays = []
