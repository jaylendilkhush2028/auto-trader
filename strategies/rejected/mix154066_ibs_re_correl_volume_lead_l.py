"""Backlog idea #154066 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: auto57261_ibs_reversion; sp2_correlation_regime_34799; sp7_volume_reversal_73925; sp1_lead_lag_23339.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 154066
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: auto57261_ibs_reversion; sp2_correlation_regime_34799; sp7_volume_reversal_73925; sp1_lead_lag_23339."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SHY", "IWM", "DIA", "LQD", "TLT", "GLD", "IEF", "SPY"]
    trade_symbols = ["TQQQ", "SHY", "QQQ", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.188, 'exit': 0.7, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'IWM', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 15, 'lookback': 504, 'q': 0.85, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'volume_reversal', 'symbols': ['DIA', 'QQQ', 'SHY'], 'params': {'gauge': 'DIA', 'risk_on': 'QQQ', 'risk_off': 'SHY', 'k': 7, 'vol_n': 200, 'hi': 2.0, 'lo': 0.7, 'move': 0.02, 'mode': 'filter', 'hold': 2, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'GLD', 'IEF', 'TQQQ', 'SPY'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
