"""Backlog idea #183110 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp1_lead_lag_23587; auto53521_ibs_reversion; sp2_correlation_regime_35098; sp9_amihud_regime_105048.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 183110
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp1_lead_lag_23587; auto53521_ibs_reversion; sp2_correlation_regime_35098; sp9_amihud_regime_105048."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "XLK", "IEF", "QQQ", "TQQQ", "TLT", "SPY", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY", "GLD", "IWM", "SMH"]
    trade_symbols = ["TQQQ", "TLT", "GLD", "SMH", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'IEF', 'QQQ', 'TQQQ', 'TLT', 'SPY'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 22, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 38, 'lookback': 126, 'q': 0.99, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'SHY', 'n': 4, 'lookback': 504, 'q': 0.75, 'mode': 'avoid', 'trend': 50, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'SHY']}], 'risk_parity': True}
    overlays = []
