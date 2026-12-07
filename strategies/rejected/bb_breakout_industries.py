"""Backlog idea #825 (bollinger_breakout). Generated from research/backlog.jsonl.

Buy a close above the upper 20-day band, sell at the middle band on 10 industry ETFs.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 825
    family = "bollinger_breakout"
    description = "Buy a close above the upper 20-day band, sell at the middle band on 10 industry ETFs."
    source = "Bollinger, 'Bollinger on Bollinger Bands' (2001); Lento & Gradojevic (2007)"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB"]
    trade_symbols = []
    params = {}
    overlays = []
