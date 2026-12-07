"""Backlog idea #181 (double_seven). Generated from research/backlog.jsonl.

Buy a 7-day closing low above the 200-day, sell at a 7-day closing high on SPY/QQQ/IWM/DIA.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 181
    family = "double_seven"
    description = "Buy a 7-day closing low above the 200-day, sell at a 7-day closing high on SPY/QQQ/IWM/DIA."
    source = "Connors & Alvarez, 'Short Term Trading Strategies That Work' (2008): Double 7s"
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    trade_symbols = []
    params = {}
    overlays = []
