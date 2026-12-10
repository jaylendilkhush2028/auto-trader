"""Backlog idea #149462 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp7_lead_lag_72299; sp4_ibs_reversion_43506; sp1_correlation_regime_29801.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 149462
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp7_lead_lag_72299; sp4_ibs_reversion_43506; sp1_correlation_regime_29801."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLU", "UPRO", "SHY", "IEF", "XLK", "SPY", "SMH", "TQQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLB"]
    trade_symbols = ["TQQQ", "IEF", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XLU', 'UPRO', 'SHY', 'IEF', 'XLK', 'SPY', 'SMH', 'TQQQ'], 'params': {'leader': 'XLU', 'n': 32, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': True}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.64, 'max_hold': 5, 'trend': 0}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 10, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
