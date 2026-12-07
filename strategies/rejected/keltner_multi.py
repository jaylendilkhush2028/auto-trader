"""Backlog idea #27 (keltner_breakout). Generated from research/backlog.jsonl.

Buy a close above EMA(20)+2 ATR, sell below the EMA on a 10-ETF multi-asset set.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 27
    family = "keltner_breakout"
    description = "Buy a close above EMA(20)+2 ATR, sell below the EMA on a 10-ETF multi-asset set."
    source = "Keltner (1960) channels as revised by Raschke; Kaufman, 'Trading Systems and Methods'"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF"]
    trade_symbols = []
    params = {}
    overlays = []
