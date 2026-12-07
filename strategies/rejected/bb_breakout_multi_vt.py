"""Backlog idea #92 (bollinger_breakout). Generated from research/backlog.jsonl.

Buy a close above the upper 20-day band, sell at the middle band (positions sized to 10% target volatility) on a 10-ETF multi-asset set.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 92
    family = "bollinger_breakout"
    description = "Buy a close above the upper 20-day band, sell at the middle band (positions sized to 10% target volatility) on a 10-ETF multi-asset set."
    source = "Bollinger, 'Bollinger on Bollinger Bands' (2001); Lento & Gradojevic (2007)"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
