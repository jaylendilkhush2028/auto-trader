"""Backlog idea #431871 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix373038_lead_lag; ix371104_amihud_regime; ix374705_volume_reversal.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431871
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix373038_lead_lag; ix371104_amihud_regime; ix374705_volume_reversal."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "SHY", "SPY", "TLT", "TQQQ", "GLD", "DIA", "UPRO", "IEF", "IWM", "SMH", "XLK"]
    trade_symbols = ["UPRO", "IEF", "TQQQ", "GLD", "XLK"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'SPY', 'TLT', 'TQQQ', 'GLD', 'DIA', 'UPRO', 'IEF'], 'params': {'leader': 'LQD', 'n': 454, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 42, 'lookback': 76, 'q': 0.6, 'mode': 'rebound', 'trend': 250, 'freq': 'W', 'fast': 5}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'volume_reversal', 'symbols': ['QQQ', 'XLK', 'GLD'], 'params': {'gauge': 'QQQ', 'risk_on': 'XLK', 'risk_off': 'GLD', 'k': 8, 'vol_n': 200, 'hi': 1.2, 'lo': 0.9, 'move': 0.0, 'mode': 'filter', 'hold': 3, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['XLK', 'GLD']}], 'risk_parity': False}
    overlays = []
