"""Backlog idea #655 (sma_trend). Generated from research/backlog.jsonl.

Faber timing: hold each ETF above its 10-month (210-day) average, checked monthly on 18 country ETFs.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 655
    family = "sma_trend"
    description = "Faber timing: hold each ETF above its 10-month (210-day) average, checked monthly on 18 country ETFs."
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=962461"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    trade_symbols = []
    params = {'n': 210, 'freq': 'M'}
    overlays = []
