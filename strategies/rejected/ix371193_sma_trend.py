"""Backlog idea #371193 (sma_trend). Generated from research/backlog.jsonl.

Hold SPY while it closes above its 150-day average (weekly check) | slight adjustment: + market trend exit.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371193
    family = "sma_trend"
    description = "Hold SPY while it closes above its 150-day average (weekly check) | slight adjustment: + market trend exit."
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=962461"
    symbols = ["SPY"]
    trade_symbols = []
    params = {'n': 150, 'freq': 'W'}
    overlays = ['market_trend']
