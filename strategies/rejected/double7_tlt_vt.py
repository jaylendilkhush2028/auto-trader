"""Backlog idea #804 (double_seven). Generated from research/backlog.jsonl.

Buy a 7-day closing low, sell at a 7-day closing high (positions sized to 10% target volatility) on TLT.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 804
    family = "double_seven"
    description = "Buy a 7-day closing low, sell at a 7-day closing high (positions sized to 10% target volatility) on TLT."
    source = "Connors & Alvarez, 'Short Term Trading Strategies That Work' (2008): Double 7s"
    symbols = ["TLT"]
    trade_symbols = []
    params = {'trend': 0}
    overlays = ['vol_target']
