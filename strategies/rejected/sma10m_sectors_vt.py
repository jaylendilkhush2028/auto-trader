"""Backlog idea #753 (sma_trend). Generated from research/backlog.jsonl.

Faber timing: hold each ETF above its 10-month (210-day) average, checked monthly (positions sized to 10% target volatility) on the 9 SPDR sectors.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 753
    family = "sma_trend"
    description = "Faber timing: hold each ETF above its 10-month (210-day) average, checked monthly (positions sized to 10% target volatility) on the 9 SPDR sectors."
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=962461"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {'n': 210, 'freq': 'M'}
    overlays = ['vol_target']
