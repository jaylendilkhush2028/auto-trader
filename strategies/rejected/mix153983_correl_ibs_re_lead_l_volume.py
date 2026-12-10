"""Backlog idea #153983 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_correlation_regime_29801; sp1_ibs_reversion_18807; sp1_lead_lag_22792; sp7_volume_reversal_73869.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 153983
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_correlation_regime_29801; sp1_ibs_reversion_18807; sp1_lead_lag_22792; sp7_volume_reversal_73869."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "SHY", "LQD", "SPY", "DIA", "QQQ", "IEF"]
    trade_symbols = ["TQQQ", "SHY", "QQQ", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 10, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'SHY', 'SPY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 101, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'volume_reversal', 'symbols': ['DIA', 'QQQ', 'SHY', 'IEF'], 'params': {'gauge': 'DIA', 'risk_on': 'QQQ', 'risk_off': 'IEF', 'k': 10, 'vol_n': 200, 'hi': 2.0, 'lo': 0.99, 'move': 0.02, 'mode': 'filter', 'hold': 1, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
