"""Backlog idea #1813 (xs_ma_distance). Generated from research/backlog.jsonl.

Top 3 by 21-day/200-day moving-average ratio (only if above 1), monthly (positions sized to 10% target volatility) on the 9 SPDR sectors.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1813
    family = "xs_ma_distance"
    description = "Top 3 by 21-day/200-day moving-average ratio (only if above 1), monthly (positions sized to 10% target volatility) on the 9 SPDR sectors."
    source = "Avramov, Kaplanski & Subrahmanyam, 'Moving Average Distance as a Predictor of Equity Returns' (Rev. Financial Economics 2021) https://ideas.repec.org/a/wly/revfec/v39y2021i2p127-145.html"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
