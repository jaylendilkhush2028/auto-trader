"""Backlog idea #1847 (xs_ma_distance). Generated from research/backlog.jsonl.

Hold the top 2 by 21-day/200-day moving-average ratio (only if above 1), monthly on US style ETFs (value/growth/size).
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1847
    family = "xs_ma_distance"
    description = "Hold the top 2 by 21-day/200-day moving-average ratio (only if above 1), monthly on US style ETFs (value/growth/size)."
    source = "Avramov, Kaplanski & Subrahmanyam, 'Moving Average Distance as a Predictor of Equity Returns' (Rev. Financial Economics 2021) https://ideas.repec.org/a/wly/revfec/v39y2021i2p127-145.html"
    symbols = ["IWD", "IWF", "IWN", "IWO", "MDY", "SPY"]
    trade_symbols = []
    params = {'top_k': 2}
    overlays = []
