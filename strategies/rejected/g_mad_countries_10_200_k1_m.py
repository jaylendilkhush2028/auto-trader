"""Backlog idea #6174 (xs_ma_distance). Generated from research/backlog.jsonl.

Hold the top 1 of 18 country ETFs by 10/200-day moving-average ratio (above 1 only)
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 6174
    family = "xs_ma_distance"
    description = "Hold the top 1 of 18 country ETFs by 10/200-day moving-average ratio (above 1 only)"
    source = "Avramov, Kaplanski & Subrahmanyam, 'Moving Average Distance as a Predictor of Equity Returns' (Rev. Financial Economics 2021) https://ideas.repec.org/a/wly/revfec/v39y2021i2p127-145.html"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    trade_symbols = []
    params = {'short': 10, 'long': 200, 'top_k': 1, 'freq': 'M'}
    overlays = []
