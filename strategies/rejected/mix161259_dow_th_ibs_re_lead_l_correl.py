"""Backlog idea #161259 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp13_dow_theory_regime_157652; sp1_ibs_reversion_18967; auto57782_lead_lag; sp5_correlation_regime_50316.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 161259
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp13_dow_theory_regime_157652; sp1_ibs_reversion_18967; auto57782_lead_lag; sp5_correlation_regime_50316."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DIA", "IYT", "QLD", "GLD", "TQQQ", "HYG", "QQQ", "IEF", "SPY", "TLT", "UPRO", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["QLD", "GLD", "TQQQ", "TLT", "IEF"]
    params = {'parts': [{'family': 'dow_theory_regime', 'symbols': ['DIA', 'IYT', 'QLD', 'GLD'], 'params': {'industrials': 'DIA', 'transports': 'IYT', 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 20, 'mode': 'confirm', 'ma': 50, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'TLT', 'UPRO', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 10, 'lookback': 252, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
