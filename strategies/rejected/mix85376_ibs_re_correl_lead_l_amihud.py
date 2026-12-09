"""Backlog idea #85376 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp4_ibs_reversion_43702; auto53428_correlation_regime; sp4_lead_lag_43898; sp5_amihud_regime_51260.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 85376
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp4_ibs_reversion_43702; auto53428_correlation_regime; sp4_lead_lag_43898; sp5_amihud_regime_51260."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "SPY", "HYG", "SHY", "TLT", "IWM"]
    trade_symbols = ["TQQQ", "IEF", "TLT", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.8, 'max_hold': 4, 'trend': 0}, 'overlays': ['time_exit'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 42, 'lookback': 252, 'q': 0.85, 'trend': 0, 'freq': 'W'}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'IEF', 'TQQQ', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['breakeven'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'TQQQ', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 5, 'lookback': 504, 'q': 0.9, 'mode': 'avoid', 'trend': 50, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
