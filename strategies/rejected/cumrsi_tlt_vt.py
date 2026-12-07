"""Backlog idea #801 (cumulative_rsi). Generated from research/backlog.jsonl.

Buy when 2-day cumulative RSI(2) < 35, sell on RSI(2) > 65 (positions sized to 10% target volatility) on TLT.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 801
    family = "cumulative_rsi"
    description = "Buy when 2-day cumulative RSI(2) < 35, sell on RSI(2) > 65 (positions sized to 10% target volatility) on TLT."
    source = "Connors & Alvarez, 'High Probability ETF Trading' (2009): cumulative RSI"
    symbols = ["TLT"]
    trade_symbols = []
    params = {'trend': 0}
    overlays = ['vol_target']
