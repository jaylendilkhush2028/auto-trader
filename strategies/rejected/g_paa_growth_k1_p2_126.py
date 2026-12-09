"""Backlog idea #3044 (protective_aa). Generated from research/backlog.jsonl.

Keller PAA: top 1 of QQQ/XLK/SMH/XLY/XLV/IWM above their 126-day average, protection 2
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3044
    family = "protective_aa"
    description = "Keller PAA: top 1 of QQQ/XLK/SMH/XLY/XLV/IWM above their 126-day average, protection 2"
    source = "Keller & Keuning, 'Protective Asset Allocation' (SSRN 2016) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF"]
    trade_symbols = []
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['IEF'], 'top_k': 1, 'protection': 2, 'n': 126}
    overlays = []
