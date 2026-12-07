"""Backlog idea #396 (tsmom). Generated from research/backlog.jsonl.

Hold each ETF whose 12-month return (skip last month) is positive, monthly on 18 country ETFs.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 396
    family = "tsmom"
    description = "Hold each ETF whose 12-month return (skip last month) is positive, monthly on 18 country ETFs."
    source = "Moskowitz, Ooi & Pedersen, 'Time Series Momentum' (JFE 2012) https://doi.org/10.1016/j.jfineco.2011.11.003"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    trade_symbols = []
    params = {'n': 252, 'skip': 21}
    overlays = []
