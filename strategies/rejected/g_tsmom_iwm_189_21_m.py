"""Backlog idea #4308 (tsmom). Generated from research/backlog.jsonl.

Hold IWM while its 189-day return (skipping 21 days) is positive, monthly
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 4308
    family = "tsmom"
    description = "Hold IWM while its 189-day return (skipping 21 days) is positive, monthly"
    source = "Moskowitz, Ooi & Pedersen, 'Time Series Momentum' (JFE 2012) https://doi.org/10.1016/j.jfineco.2011.11.003"
    symbols = ["IWM"]
    trade_symbols = []
    params = {'n': 189, 'skip': 21, 'freq': 'M'}
    overlays = []
