"""Backlog idea #371169 (xs_ma_distance). Generated from research/backlog.jsonl.

Hold the top 2 of SPY/QQQ/IWM/DIA by 50/100-day moving-average ratio (above 1 only) | slight adjustment: + atr filter exit.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371169
    family = "xs_ma_distance"
    description = "Hold the top 2 of SPY/QQQ/IWM/DIA by 50/100-day moving-average ratio (above 1 only) | slight adjustment: + atr filter exit."
    source = "Avramov, Kaplanski & Subrahmanyam, 'Moving Average Distance as a Predictor of Equity Returns' (Rev. Financial Economics 2021) https://ideas.repec.org/a/wly/revfec/v39y2021i2p127-145.html"
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    trade_symbols = []
    params = {'short': 50, 'long': 100, 'top_k': 2, 'freq': 'W'}
    overlays = ['atr_filter']
