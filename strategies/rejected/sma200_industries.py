"""Backlog idea #819 (sma_trend). Generated from research/backlog.jsonl.

Hold each ETF while it closes above its 200-day average on 10 industry ETFs.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 819
    family = "sma_trend"
    description = "Hold each ETF while it closes above its 200-day average on 10 industry ETFs."
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=962461"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB"]
    trade_symbols = []
    params = {'n': 200}
    overlays = []
