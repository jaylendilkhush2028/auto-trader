"""Backlog idea #75 (williams_r). Generated from research/backlog.jsonl.

Buy when Williams %R(10) < -90 above the 200-day, sell above -30 (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 75
    family = "williams_r"
    description = "Buy when Williams %R(10) < -90 above the 200-day, sell above -30 (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA."
    source = "Williams, %R oscillator (1973); Connors & Alvarez (2008)"
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    trade_symbols = []
    params = {}
    overlays = ['crash_vol']
