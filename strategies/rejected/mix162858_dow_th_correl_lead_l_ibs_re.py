"""Backlog idea #162858 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp13_dow_theory_regime_157865; sp5_correlation_regime_49971; auto53602_lead_lag; sp1_ibs_reversion_18936.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 162858
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp13_dow_theory_regime_157865; sp5_correlation_regime_49971; auto53602_lead_lag; sp1_ibs_reversion_18936."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "IYT", "UPRO", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "TQQQ", "HYG", "IEF", "GLD"]
    trade_symbols = ["UPRO", "SHY", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'dow_theory_regime', 'symbols': ['SPY', 'IYT', 'UPRO', 'SHY'], 'params': {'industrials': 'SPY', 'transports': 'IYT', 'risk_on': 'UPRO', 'risk_off': 'SHY', 'n': 20, 'mode': 'confirm', 'ma': 150, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'DIA', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 101, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'IEF', 'SHY', 'GLD'], 'params': {'leader': 'HYG', 'n': 14, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
