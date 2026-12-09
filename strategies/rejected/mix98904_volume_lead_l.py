"""Backlog idea #98904 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix86462_volume_reversal; auto57620_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 98904
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix86462_volume_reversal; auto57620_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "TQQQ", "TLT", "LQD", "QQQ", "GLD", "IEF"]
    trade_symbols = ["TQQQ", "TLT", "IEF"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['SPY', 'TQQQ', 'TLT'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'k': 5, 'vol_n': 160, 'hi': 1.2, 'lo': 0.9, 'move': 0.01, 'mode': 'filter', 'hold': 10, 'trend': 200, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'GLD', 'IEF', 'TQQQ', 'SPY'], 'params': {'leader': 'LQD', 'n': 140, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
