"""Backlog idea #135397 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: ix50738_ibs_reversion; sp6_amihud_regime_66376; sp6_volume_reversal_68848; sp1_lead_lag_23087 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 135397
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: ix50738_ibs_reversion; sp6_amihud_regime_66376; sp6_volume_reversal_68848; sp1_lead_lag_23087 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "DIA", "SHY", "GLD", "QQQ", "HYG", "TLT"]
    trade_symbols = ["TQQQ", "GLD", "QQQ", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.84, 'max_hold': 9, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['SPY', 'DIA', 'SHY', 'GLD', 'TQQQ'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 42, 'lookback': 126, 'q': 0.75, 'mode': 'rebound', 'trend': 0, 'freq': 'W', 'fast': 1}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'volume_reversal', 'symbols': ['DIA', 'QQQ', 'GLD'], 'params': {'gauge': 'DIA', 'risk_on': 'QQQ', 'risk_off': 'GLD', 'k': 10, 'vol_n': 20, 'hi': 1.5, 'lo': 0.9, 'move': 0.005, 'mode': 'filter', 'hold': 21, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'TLT', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': True}
    overlays = ['market_trend']
