"""Backlog idea #1782 (xs_ma_distance). Generated from research/backlog.jsonl.

Top 3 by 21/200-day moving-average ratio; slots without a ratio above 1 go to IEF on a 10-ETF multi-asset set.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1782
    family = "xs_ma_distance"
    description = "Top 3 by 21/200-day moving-average ratio; slots without a ratio above 1 go to IEF on a 10-ETF multi-asset set."
    source = "Avramov, Kaplanski & Subrahmanyam, 'Moving Average Distance as a Predictor of Equity Returns' (Rev. Financial Economics 2021) https://ideas.repec.org/a/wly/revfec/v39y2021i2p127-145.html"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF"]
    trade_symbols = []
    params = {'risky': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD'], 'safe': ['IEF']}
    overlays = []
