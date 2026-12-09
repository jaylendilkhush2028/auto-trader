"""Backlog idea #8494 (tsmom). Generated from research/backlog.jsonl.

Hold SSO while its 252-day return (skipping 0 days) is positive, monthly
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8494
    family = "tsmom"
    description = "Hold SSO while its 252-day return (skipping 0 days) is positive, monthly"
    source = "Moskowitz, Ooi & Pedersen, 'Time Series Momentum' (JFE 2012) https://doi.org/10.1016/j.jfineco.2011.11.003"
    symbols = ["SSO"]
    trade_symbols = []
    params = {'n': 252, 'skip': 0, 'freq': 'M'}
    overlays = []
