"""Backlog idea #89 (tsmom). Generated from research/backlog.jsonl.

Hold each ETF whose 12-month return (skip last month) is positive, monthly (positions sized to 10% target volatility) on a 10-ETF multi-asset set.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 89
    family = "tsmom"
    description = "Hold each ETF whose 12-month return (skip last month) is positive, monthly (positions sized to 10% target volatility) on a 10-ETF multi-asset set."
    source = "Moskowitz, Ooi & Pedersen, 'Time Series Momentum' (JFE 2012) https://doi.org/10.1016/j.jfineco.2011.11.003"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF"]
    trade_symbols = []
    params = {'n': 252, 'skip': 21}
    overlays = ['vol_target']
