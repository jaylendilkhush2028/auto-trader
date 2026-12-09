"""Backlog idea #8526 (macd_trend). Generated from research/backlog.jsonl.

Hold TQQQ while MACD(19,39) is above its 9-day signal and above zero
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8526
    family = "macd_trend"
    description = "Hold TQQQ while MACD(19,39) is above its 9-day signal and above zero"
    source = "Chong & Ng, 'Technical analysis and the London stock exchange: MACD and RSI rules' (AEL 2008) https://doi.org/10.1080/13504850600993598"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'fast': 19, 'slow': 39, 'sig': 9}
    overlays = []
