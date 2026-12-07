"""Backlog idea #533 (keltner_breakout). Generated from research/backlog.jsonl.

Buy a close above EMA(20)+2 ATR, sell below the EMA (positions sized to 10% target volatility) on the 9 SPDR sectors.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 533
    family = "keltner_breakout"
    description = "Buy a close above EMA(20)+2 ATR, sell below the EMA (positions sized to 10% target volatility) on the 9 SPDR sectors."
    source = "Keltner (1960) channels as revised by Raschke; Kaufman, 'Trading Systems and Methods'"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
