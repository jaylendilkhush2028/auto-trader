"""Backlog idea #152439 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp7_volume_reversal_73346; sp1_lead_lag_23339; sp7_ibs_reversion_70884.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 152439
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp7_volume_reversal_73346; sp1_lead_lag_23339; sp7_ibs_reversion_70884."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "SMH", "LQD", "QQQ", "TLT", "GLD", "IEF", "TQQQ"]
    trade_symbols = ["SMH", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['SPY', 'SMH'], 'params': {'gauge': 'SPY', 'risk_on': 'SMH', 'risk_off': 'cash', 'k': 10, 'vol_n': 50, 'hi': 2.0, 'lo': 0.9, 'move': 0.005, 'mode': 'filter', 'hold': 3, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'GLD', 'IEF', 'TQQQ', 'SPY'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 4, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
