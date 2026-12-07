"""Backlog idea #446 (trend_ensemble). Generated from research/backlog.jsonl.

Exposure = share of 1/3/6/12-month returns that are positive, weekly on 6 commodity ETFs.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 446
    family = "trend_ensemble"
    description = "Exposure = share of 1/3/6/12-month returns that are positive, weekly on 6 commodity ETFs."
    source = "Hurst, Ooi & Pedersen, 'A Century of Evidence on Trend-Following Investing' (2017) https://www.aqr.com/Insights/Research/Journal-Article/A-Century-of-Evidence-on-Trend-Following-Investing"
    symbols = ["GLD", "SLV", "DBC", "USO", "DBA", "GDX"]
    trade_symbols = []
    params = {}
    overlays = []
