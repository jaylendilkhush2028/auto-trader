"""Backlog idea #6 (three_day_lows). Generated from research/backlog.jsonl.

Buy after 3 lower highs and lower lows below the 5-day average (above the 200-day), sell above the 5-day (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 6
    family = "three_day_lows"
    description = "Buy after 3 lower highs and lower lows below the 5-day average (above the 200-day), sell above the 5-day (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA."
    source = "Connors & Alvarez, 'High Probability ETF Trading' (2009): 3-day high/low method"
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
