"""Backlog idea #111 (same_month_seasonality). Generated from research/backlog.jsonl.

Hold the 3 ETFs with the best average return in the coming calendar month over the last 5 years on 18 country ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 111
    family = "same_month_seasonality"
    description = "Hold the 3 ETFs with the best average return in the coming calendar month over the last 5 years on 18 country ETFs."
    source = "Heston & Sadka, 'Seasonality in the cross-section of stock returns' (JFE 2008); Quantpedia sector seasonality https://quantpedia.com/front-running-seasonality-in-us-stock-sectors/"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    trade_symbols = []
    params = {}
    overlays = []
