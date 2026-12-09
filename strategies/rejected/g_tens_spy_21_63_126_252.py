"""Backlog idea #2014 (trend_ensemble). Generated from research/backlog.jsonl.

SPY exposure = share of 21/63/126/252-day returns that are positive, weekly
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2014
    family = "trend_ensemble"
    description = "SPY exposure = share of 21/63/126/252-day returns that are positive, weekly"
    source = "Hurst, Ooi & Pedersen, 'A Century of Evidence on Trend-Following Investing' (2017) https://www.aqr.com/Insights/Research/Journal-Article/A-Century-of-Evidence-on-Trend-Following-Investing"
    symbols = ["SPY"]
    trade_symbols = []
    params = {'lookbacks': [21, 63, 126, 252]}
    overlays = []
