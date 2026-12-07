"""Backlog idea #279 (sma_trend). Generated from research/backlog.jsonl.

Faber timing: hold each ETF above its 10-month (210-day) average, checked monthly on Faber's 5 asset classes.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 279
    family = "sma_trend"
    description = "Faber timing: hold each ETF above its 10-month (210-day) average, checked monthly on Faber's 5 asset classes."
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=962461"
    symbols = ["SPY", "EFA", "IEF", "VNQ", "DBC"]
    trade_symbols = []
    params = {'n': 210, 'freq': 'M'}
    overlays = []
