"""Backlog idea #735 (cumulative_rsi). Generated from research/backlog.jsonl.

Buy when 2-day cumulative RSI(2) < 35 above the 200-day, sell on RSI(2) > 65 (positions sized to 10% target volatility) on 18 country ETFs.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 735
    family = "cumulative_rsi"
    description = "Buy when 2-day cumulative RSI(2) < 35 above the 200-day, sell on RSI(2) > 65 (positions sized to 10% target volatility) on 18 country ETFs."
    source = "Connors & Alvarez, 'High Probability ETF Trading' (2009): cumulative RSI"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
