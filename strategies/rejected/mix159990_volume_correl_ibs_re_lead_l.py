"""Backlog idea #159990 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp7_volume_reversal_74134; sp1_correlation_regime_29410; sp1_ibs_reversion_18936; sp1_lead_lag_22792.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 159990
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp7_volume_reversal_74134; sp1_correlation_regime_29410; sp1_ibs_reversion_18936; sp1_lead_lag_22792."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "GLD", "LQD"]
    trade_symbols = ["QQQ", "SHY", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['SPY', 'QQQ', 'SHY'], 'params': {'gauge': 'SPY', 'risk_on': 'QQQ', 'risk_off': 'SHY', 'k': 10, 'vol_n': 20, 'hi': 1.2, 'lo': 0.7, 'move': 0.005, 'mode': 'filter', 'hold': 21, 'trend': 35, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 10, 'lookback': 126, 'q': 0.7, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'SHY', 'SPY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 101, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
