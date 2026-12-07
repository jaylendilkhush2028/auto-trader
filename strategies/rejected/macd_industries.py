"""Backlog idea #827 (macd_trend). Generated from research/backlog.jsonl.

Hold while MACD(12,26) is above its signal line and above zero on 10 industry ETFs.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 827
    family = "macd_trend"
    description = "Hold while MACD(12,26) is above its signal line and above zero on 10 industry ETFs."
    source = "Chong & Ng, 'Technical analysis and the London stock exchange: MACD and RSI rules' (AEL 2008) https://doi.org/10.1080/13504850600993598"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB"]
    trade_symbols = []
    params = {}
    overlays = []
