"""Backlog idea #86 (sma_trend). Generated from research/backlog.jsonl.

Hold each ETF while it closes above its 200-day average (positions sized to 10% target volatility) on a 10-ETF multi-asset set.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 86
    family = "sma_trend"
    description = "Hold each ETF while it closes above its 200-day average (positions sized to 10% target volatility) on a 10-ETF multi-asset set."
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=962461"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF"]
    trade_symbols = []
    params = {'n': 200}
    overlays = ['vol_target']
