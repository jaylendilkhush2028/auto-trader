"""Backlog idea #734 (rsi_reversion). Generated from research/backlog.jsonl.

Buy when RSI(2) < 10 above the 200-day, sell when RSI(2) > 70 (positions sized to 10% target volatility) on 18 country ETFs.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 734
    family = "rsi_reversion"
    description = "Buy when RSI(2) < 10 above the 200-day, sell when RSI(2) > 70 (positions sized to 10% target volatility) on 18 country ETFs."
    source = "Connors & Alvarez, 'Short Term Trading Strategies That Work' (2008)"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
