"""Backlog idea #8541 (macd_trend). Generated from research/backlog.jsonl.

Hold TQQQ while MACD(24,52) is above its 18-day signal and above zero
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8541
    family = "macd_trend"
    description = "Hold TQQQ while MACD(24,52) is above its 18-day signal and above zero"
    source = "Chong & Ng, 'Technical analysis and the London stock exchange: MACD and RSI rules' (AEL 2008) https://doi.org/10.1080/13504850600993598"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'fast': 24, 'slow': 52, 'sig': 18}
    overlays = []
