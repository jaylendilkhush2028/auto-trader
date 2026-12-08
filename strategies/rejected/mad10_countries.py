"""Backlog idea #1819 (xs_ma_distance). Generated from research/backlog.jsonl.

Top 3 by 10-day/200-day moving-average ratio (only if above 1), monthly on 18 country ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1819
    family = "xs_ma_distance"
    description = "Top 3 by 10-day/200-day moving-average ratio (only if above 1), monthly on 18 country ETFs."
    source = "Avramov, Kaplanski & Subrahmanyam, 'Moving Average Distance as a Predictor of Equity Returns' (Rev. Financial Economics 2021) https://ideas.repec.org/a/wly/revfec/v39y2021i2p127-145.html"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    trade_symbols = []
    params = {'short': 10}
    overlays = []
