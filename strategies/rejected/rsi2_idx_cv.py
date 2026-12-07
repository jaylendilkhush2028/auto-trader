"""Backlog idea #67 (rsi_reversion). Generated from research/backlog.jsonl.

Buy when RSI(2) < 10 above the 200-day, sell when RSI(2) > 70 (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 67
    family = "rsi_reversion"
    description = "Buy when RSI(2) < 10 above the 200-day, sell when RSI(2) > 70 (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA."
    source = "Connors & Alvarez, 'Short Term Trading Strategies That Work' (2008)"
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    trade_symbols = []
    params = {}
    overlays = ['crash_vol']
