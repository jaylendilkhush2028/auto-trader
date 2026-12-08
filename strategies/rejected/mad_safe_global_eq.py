"""Backlog idea #1784 (xs_ma_distance). Generated from research/backlog.jsonl.

Top 3 by 21/200-day moving-average ratio; slots without a ratio above 1 go to IEF on 6 global equity ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1784
    family = "xs_ma_distance"
    description = "Top 3 by 21/200-day moving-average ratio; slots without a ratio above 1 go to IEF on 6 global equity ETFs."
    source = "Avramov, Kaplanski & Subrahmanyam, 'Moving Average Distance as a Predictor of Equity Returns' (Rev. Financial Economics 2021) https://ideas.repec.org/a/wly/revfec/v39y2021i2p127-145.html"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "IEF"]
    trade_symbols = []
    params = {'risky': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ'], 'safe': ['IEF']}
    overlays = []
