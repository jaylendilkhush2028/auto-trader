"""Backlog idea #54 (min_variance_trend). Generated from research/backlog.jsonl.

Long-only minimum-variance (shrunk covariance) across assets above their 200-day, monthly on a 10-ETF multi-asset set.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 54
    family = "min_variance_trend"
    description = "Long-only minimum-variance (shrunk covariance) across assets above their 200-day, monthly on a 10-ETF multi-asset set."
    source = "Clarke, de Silva & Thorley, 'Minimum-Variance Portfolios' (JPM 2006); Keller, Elastic Asset Allocation https://doi.org/10.3905/jpm.2006.661366"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF"]
    trade_symbols = []
    params = {}
    overlays = []
