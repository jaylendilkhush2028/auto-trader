"""Backlog idea #498 (keltner_breakout). Generated from research/backlog.jsonl.

Buy a close above EMA(20)+2 ATR, sell below the EMA on 8 bond ETFs.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 498
    family = "keltner_breakout"
    description = "Buy a close above EMA(20)+2 ATR, sell below the EMA on 8 bond ETFs."
    source = "Keltner (1960) channels as revised by Raschke; Kaufman, 'Trading Systems and Methods'"
    symbols = ["TLT", "IEF", "SHY", "LQD", "HYG", "TIP", "AGG", "EMB"]
    trade_symbols = []
    params = {}
    overlays = []
