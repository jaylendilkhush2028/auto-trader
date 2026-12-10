"""Backlog idea #183163 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp8_correlation_regime_90692; sp1_ibs_reversion_19404; sp7_lead_lag_72500; sp9_protective_aa_105000.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 183163
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp8_correlation_regime_90692; sp1_ibs_reversion_19404; sp7_lead_lag_72500; sp9_protective_aa_105000."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "UPRO", "GLD", "DIA", "TQQQ", "HYG", "QQQ", "TLT", "SHY", "SMH", "IWM"]
    trade_symbols = ["UPRO", "GLD", "TQQQ", "SHY", "QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'UPRO', 'GLD', 'DIA'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 12, 'lookback': 252, 'q': 0.8, 'trend': 250, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'TLT', 'SPY', 'SHY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['IEF'], 'top_k': 6, 'protection': 1, 'n': 141}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
