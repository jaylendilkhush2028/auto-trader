"""Backlog idea #822 (tsmom). Generated from research/backlog.jsonl.

Hold each ETF whose 12-month return (skip last month) is positive, monthly on 10 industry ETFs.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 822
    family = "tsmom"
    description = "Hold each ETF whose 12-month return (skip last month) is positive, monthly on 10 industry ETFs."
    source = "Moskowitz, Ooi & Pedersen, 'Time Series Momentum' (JFE 2012) https://doi.org/10.1016/j.jfineco.2011.11.003"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB"]
    trade_symbols = []
    params = {'n': 252, 'skip': 21}
    overlays = []
