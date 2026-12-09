"""Backlog idea #5847 (xs_ma_distance). Generated from research/backlog.jsonl.

Hold the top 1 of US style ETFs (value/growth/size) by 10/100-day moving-average ratio (above 1 only)
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5847
    family = "xs_ma_distance"
    description = "Hold the top 1 of US style ETFs (value/growth/size) by 10/100-day moving-average ratio (above 1 only)"
    source = "Avramov, Kaplanski & Subrahmanyam, 'Moving Average Distance as a Predictor of Equity Returns' (Rev. Financial Economics 2021) https://ideas.repec.org/a/wly/revfec/v39y2021i2p127-145.html"
    symbols = ["IWD", "IWF", "IWN", "IWO", "MDY", "SPY"]
    trade_symbols = []
    params = {'short': 10, 'long': 100, 'top_k': 1, 'freq': 'W'}
    overlays = []
