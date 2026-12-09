"""Backlog idea #3456 (tsmom). Generated from research/backlog.jsonl.

Hold XLK while its 189-day return (skipping 0 days) is positive, weekly
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3456
    family = "tsmom"
    description = "Hold XLK while its 189-day return (skipping 0 days) is positive, weekly"
    source = "Moskowitz, Ooi & Pedersen, 'Time Series Momentum' (JFE 2012) https://doi.org/10.1016/j.jfineco.2011.11.003"
    symbols = ["XLK"]
    trade_symbols = []
    params = {'n': 189, 'skip': 0, 'freq': 'W'}
    overlays = []
