"""Backlog idea #476 (double_seven). Generated from research/backlog.jsonl.

Buy a 7-day closing low above the 200-day, sell at a 7-day closing high on QQQ.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 476
    family = "double_seven"
    description = "Buy a 7-day closing low above the 200-day, sell at a 7-day closing high on QQQ."
    source = "Connors & Alvarez, 'Short Term Trading Strategies That Work' (2008): Double 7s"
    symbols = ["QQQ"]
    trade_symbols = []
    params = {}
    overlays = []
