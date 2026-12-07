"""Backlog idea #4 (pctb_reversion). Generated from research/backlog.jsonl.

Buy after 3 closes with Bollinger %b < 0.2 above the 200-day, sell at %b > 0.8 (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 4
    family = "pctb_reversion"
    description = "Buy after 3 closes with Bollinger %b < 0.2 above the 200-day, sell at %b > 0.8 (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA."
    source = "Connors & Alvarez, 'High Probability ETF Trading' (2009): %b strategy"
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
