"""Backlog idea #203 (keltner_breakout). Generated from research/backlog.jsonl.

Buy a close above EMA(20)+2 ATR, sell below the EMA on Faber's 5 asset classes.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 203
    family = "keltner_breakout"
    description = "Buy a close above EMA(20)+2 ATR, sell below the EMA on Faber's 5 asset classes."
    source = "Keltner (1960) channels as revised by Raschke; Kaufman, 'Trading Systems and Methods'"
    symbols = ["SPY", "EFA", "IEF", "VNQ", "DBC"]
    trade_symbols = []
    params = {}
    overlays = []
