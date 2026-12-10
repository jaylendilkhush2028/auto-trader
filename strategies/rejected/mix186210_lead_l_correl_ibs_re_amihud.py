"""Backlog idea #186210 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp7_lead_lag_72500; sp2_correlation_regime_34634; sp1_ibs_reversion_19284; sp9_amihud_regime_105822.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 186210
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp7_lead_lag_72500; sp2_correlation_regime_34634; sp1_ibs_reversion_19284; sp9_amihud_regime_105822."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "TLT", "SPY", "SHY", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "IWM", "IEF", "GLD"]
    trade_symbols = ["TQQQ", "SHY", "QQQ", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'TLT', 'SPY', 'SHY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'DIA', 'IWM', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 126, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['SPY', 'TQQQ', 'SHY', 'QQQ', 'IEF', 'GLD', 'TLT'], 'params': {'gauge': 'SPY', 'risk_on': 'QQQ', 'risk_off': 'TLT', 'n': 63, 'lookback': 252, 'q': 0.75, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 3}, 'overlays': [], 'trade_symbols': ['QQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
