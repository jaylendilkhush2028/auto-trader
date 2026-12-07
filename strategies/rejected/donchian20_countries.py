"""Backlog idea #656 (donchian). Generated from research/backlog.jsonl.

Short Turtle breakout: buy a 20-day high, sell a 10-day low on 18 country ETFs.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 656
    family = "donchian"
    description = "Short Turtle breakout: buy a 20-day high, sell a 10-day low on 18 country ETFs."
    source = "Szakmary, Shen & Sharma, 'Trend-following trading strategies in commodity futures' (JBF 2010); Turtle rules https://doi.org/10.1016/j.jbankfin.2009.08.004"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    trade_symbols = []
    params = {'entry': 20, 'exit': 10}
    overlays = []
