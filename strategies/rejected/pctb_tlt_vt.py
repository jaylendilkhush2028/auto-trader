"""Backlog idea #803 (pctb_reversion). Generated from research/backlog.jsonl.

Buy after 3 closes with Bollinger %b < 0.2, sell at %b > 0.8 (positions sized to 10% target volatility) on TLT.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 803
    family = "pctb_reversion"
    description = "Buy after 3 closes with Bollinger %b < 0.2, sell at %b > 0.8 (positions sized to 10% target volatility) on TLT."
    source = "Connors & Alvarez, 'High Probability ETF Trading' (2009): %b strategy"
    symbols = ["TLT"]
    trade_symbols = []
    params = {'trend': 0}
    overlays = ['vol_target']
