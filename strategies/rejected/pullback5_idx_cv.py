"""Backlog idea #77 (pullback_in_trend). Generated from research/backlog.jsonl.

Buy a 5% pullback from the 10-day high above the 200-day, sell at a new 10-day high (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 77
    family = "pullback_in_trend"
    description = "Buy a 5% pullback from the 10-day high above the 200-day, sell at a new 10-day high (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA."
    source = "Connors & Alvarez (2008): buy pullbacks above the 200-day"
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    trade_symbols = []
    params = {}
    overlays = ['crash_vol']
