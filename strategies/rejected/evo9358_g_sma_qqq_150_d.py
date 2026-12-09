"""Backlog idea #9358 (sma_trend). Generated from research/backlog.jsonl.

Hold QQQ while it closes above its 150-day average (daily check) | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9358
    family = "sma_trend"
    description = "Hold QQQ while it closes above its 150-day average (daily check) | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=962461"
    symbols = ["QQQ", "SPY"]
    trade_symbols = ["QQQ"]
    params = {'n': 150, 'freq': 'D'}
    overlays = ['market_trend']
