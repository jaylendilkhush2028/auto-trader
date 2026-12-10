"""Backlog idea #208270 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp7_volume_reversal_73870; sp1_lead_lag_24053.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 208270
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp7_volume_reversal_73870; sp1_lead_lag_24053."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "SPY", "TLT", "TQQQ", "IEF", "LQD", "SHY", "DIA"]
    trade_symbols = ["TQQQ", "IEF", "SHY"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['QQQ', 'SPY', 'TLT', 'TQQQ', 'IEF'], 'params': {'gauge': 'QQQ', 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'k': 1, 'vol_n': 50, 'hi': 1.75, 'lo': 0.7, 'move': 0.02, 'mode': 'filter', 'hold': 1, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'DIA', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 88, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
