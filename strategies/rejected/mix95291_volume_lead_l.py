"""Backlog idea #95291 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp6_volume_reversal_69407; sp1_lead_lag_23339.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 95291
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp6_volume_reversal_69407; sp1_lead_lag_23339."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "TQQQ", "TLT", "LQD", "QQQ", "GLD", "IEF"]
    trade_symbols = ["TQQQ", "TLT", "IEF"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['SPY', 'TQQQ', 'TLT'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'k': 5, 'vol_n': 100, 'hi': 1.2, 'lo': 0.9, 'move': 0.01, 'mode': 'filter', 'hold': 10, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'GLD', 'IEF', 'TQQQ', 'SPY'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
