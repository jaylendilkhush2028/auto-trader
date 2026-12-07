"""Backlog idea #238 (sma_trend). Generated from research/backlog.jsonl.

Hold each ETF while it closes above its 200-day average on the 9 SPDR sectors.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 238
    family = "sma_trend"
    description = "Hold each ETF while it closes above its 200-day average on the 9 SPDR sectors."
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=962461"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {'n': 200}
    overlays = []
