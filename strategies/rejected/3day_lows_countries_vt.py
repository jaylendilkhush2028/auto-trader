"""Backlog idea #739 (three_day_lows). Generated from research/backlog.jsonl.

Buy after 3 lower highs and lower lows below the 5-day average (above the 200-day), sell above the 5-day (positions sized to 10% target volatility) on 18 country ETFs.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 739
    family = "three_day_lows"
    description = "Buy after 3 lower highs and lower lows below the 5-day average (above the 200-day), sell above the 5-day (positions sized to 10% target volatility) on 18 country ETFs."
    source = "Connors & Alvarez, 'High Probability ETF Trading' (2009): 3-day high/low method"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
