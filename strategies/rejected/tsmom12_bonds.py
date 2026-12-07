"""Backlog idea #494 (tsmom). Generated from research/backlog.jsonl.

Hold each ETF whose 12-month return (skip last month) is positive, monthly on 8 bond ETFs.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 494
    family = "tsmom"
    description = "Hold each ETF whose 12-month return (skip last month) is positive, monthly on 8 bond ETFs."
    source = "Moskowitz, Ooi & Pedersen, 'Time Series Momentum' (JFE 2012) https://doi.org/10.1016/j.jfineco.2011.11.003"
    symbols = ["TLT", "IEF", "SHY", "LQD", "HYG", "TIP", "AGG", "EMB"]
    trade_symbols = []
    params = {'n': 252, 'skip': 21}
    overlays = []
