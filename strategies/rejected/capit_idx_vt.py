"""Backlog idea #13 (capitulation). Generated from research/backlog.jsonl.

Buy a 2-sigma down day on 1.5x normal volume, hold 5 days (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 13
    family = "capitulation"
    description = "Buy a 2-sigma down day on 1.5x normal volume, hold 5 days (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA."
    source = "Campbell, Grossman & Wang, 'Trading Volume and Serial Correlation in Stock Returns' (QJE 1993) https://doi.org/10.2307/2118454"
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
