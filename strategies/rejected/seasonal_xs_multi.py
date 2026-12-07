"""Backlog idea #134 (same_month_seasonality). Generated from research/backlog.jsonl.

Hold the 3 ETFs with the best average return in the coming calendar month over the last 5 years on a 10-ETF multi-asset set.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 134
    family = "same_month_seasonality"
    description = "Hold the 3 ETFs with the best average return in the coming calendar month over the last 5 years on a 10-ETF multi-asset set."
    source = "Heston & Sadka, 'Seasonality in the cross-section of stock returns' (JFE 2008); Quantpedia sector seasonality https://quantpedia.com/front-running-seasonality-in-us-stock-sectors/"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF"]
    trade_symbols = []
    params = {}
    overlays = []
