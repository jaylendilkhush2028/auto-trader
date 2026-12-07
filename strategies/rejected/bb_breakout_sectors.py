"""Backlog idea #244 (bollinger_breakout). Generated from research/backlog.jsonl.

Buy a close above the upper 20-day band, sell at the middle band on the 9 SPDR sectors.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 244
    family = "bollinger_breakout"
    description = "Buy a close above the upper 20-day band, sell at the middle band on the 9 SPDR sectors."
    source = "Bollinger, 'Bollinger on Bollinger Bands' (2001); Lento & Gradojevic (2007)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {}
    overlays = []
