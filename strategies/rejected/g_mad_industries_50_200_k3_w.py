"""Backlog idea #5432 (xs_ma_distance). Generated from research/backlog.jsonl.

Hold the top 3 of 10 industry ETFs by 50/200-day moving-average ratio (above 1 only)
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5432
    family = "xs_ma_distance"
    description = "Hold the top 3 of 10 industry ETFs by 50/200-day moving-average ratio (above 1 only)"
    source = "Avramov, Kaplanski & Subrahmanyam, 'Moving Average Distance as a Predictor of Equity Returns' (Rev. Financial Economics 2021) https://ideas.repec.org/a/wly/revfec/v39y2021i2p127-145.html"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB"]
    trade_symbols = []
    params = {'short': 50, 'long': 200, 'top_k': 3, 'freq': 'W'}
    overlays = []
