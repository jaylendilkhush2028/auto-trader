"""Backlog idea #12915 (ema_trend). Generated from research/backlog.jsonl.

[14 200 EMA] Long while price is above a (rising) 200-bar EMA. On XLK (daily), settings {'n': 100}.
Why it might work: investors under-react and then herd, so trend and momentum readings of an indicator persist for a while.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12915
    family = "ema_trend"
    description = "[14 200 EMA] Long while price is above a (rising) 200-bar EMA. On XLK (daily), settings {'n': 100}."
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007), EMA version https://papers.ssrn.com/sol3/papers.cfm?abstract_id=962461"
    symbols = ["XLK"]
    trade_symbols = []
    params = {'n': 100}
    overlays = []
