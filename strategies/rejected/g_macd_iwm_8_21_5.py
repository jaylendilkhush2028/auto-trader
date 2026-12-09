"""Backlog idea #2612 (macd_trend). Generated from research/backlog.jsonl.

Hold IWM while MACD(8,21) is above its 5-day signal and above zero
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2612
    family = "macd_trend"
    description = "Hold IWM while MACD(8,21) is above its 5-day signal and above zero"
    source = "Chong & Ng, 'Technical analysis and the London stock exchange: MACD and RSI rules' (AEL 2008) https://doi.org/10.1080/13504850600993598"
    symbols = ["IWM"]
    trade_symbols = []
    params = {'fast': 8, 'slow': 21, 'sig': 5}
    overlays = []
