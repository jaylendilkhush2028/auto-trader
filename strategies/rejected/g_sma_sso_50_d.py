"""Backlog idea #8304 (sma_trend). Generated from research/backlog.jsonl.

Hold SSO while it closes above its 50-day average (daily check)
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8304
    family = "sma_trend"
    description = "Hold SSO while it closes above its 50-day average (daily check)"
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=962461"
    symbols = ["SSO"]
    trade_symbols = []
    params = {'n': 50, 'freq': 'D'}
    overlays = []
