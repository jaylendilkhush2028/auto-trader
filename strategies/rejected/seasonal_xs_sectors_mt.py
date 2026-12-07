"""Backlog idea #293 (same_month_seasonality). Generated from research/backlog.jsonl.

Hold the 3 ETFs with the best average return in the coming calendar month over the last 5 years (only while SPY is above its 200-day) on the 9 SPDR sectors.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 293
    family = "same_month_seasonality"
    description = "Hold the 3 ETFs with the best average return in the coming calendar month over the last 5 years (only while SPY is above its 200-day) on the 9 SPDR sectors."
    source = "Heston & Sadka, 'Seasonality in the cross-section of stock returns' (JFE 2008); Quantpedia sector seasonality https://quantpedia.com/front-running-seasonality-in-us-stock-sectors/"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {}
    overlays = ['market_trend']
