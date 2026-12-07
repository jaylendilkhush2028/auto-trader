"""Backlog idea #448 (bollinger_breakout). Generated from research/backlog.jsonl.

Buy a close above the upper 20-day band, sell at the middle band on 6 commodity ETFs.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 448
    family = "bollinger_breakout"
    description = "Buy a close above the upper 20-day band, sell at the middle band on 6 commodity ETFs."
    source = "Bollinger, 'Bollinger on Bollinger Bands' (2001); Lento & Gradojevic (2007)"
    symbols = ["GLD", "SLV", "DBC", "USO", "DBA", "GDX"]
    trade_symbols = []
    params = {}
    overlays = []
