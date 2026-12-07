"""Backlog idea #204 (macd_trend). Generated from research/backlog.jsonl.

Hold while MACD(12,26) is above its signal line and above zero on Faber's 5 asset classes.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 204
    family = "macd_trend"
    description = "Hold while MACD(12,26) is above its signal line and above zero on Faber's 5 asset classes."
    source = "Chong & Ng, 'Technical analysis and the London stock exchange: MACD and RSI rules' (AEL 2008) https://doi.org/10.1080/13504850600993598"
    symbols = ["SPY", "EFA", "IEF", "VNQ", "DBC"]
    trade_symbols = []
    params = {}
    overlays = []
