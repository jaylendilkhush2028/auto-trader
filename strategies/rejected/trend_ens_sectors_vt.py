"""Backlog idea #530 (trend_ensemble). Generated from research/backlog.jsonl.

Exposure = share of 1/3/6/12-month returns that are positive, weekly (positions sized to 10% target volatility) on the 9 SPDR sectors.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 530
    family = "trend_ensemble"
    description = "Exposure = share of 1/3/6/12-month returns that are positive, weekly (positions sized to 10% target volatility) on the 9 SPDR sectors."
    source = "Hurst, Ooi & Pedersen, 'A Century of Evidence on Trend-Following Investing' (2017) https://www.aqr.com/Insights/Research/Journal-Article/A-Century-of-Evidence-on-Trend-Following-Investing"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
