"""Backlog idea #534 (macd_trend). Generated from research/backlog.jsonl.

Hold while MACD(12,26) is above its signal line and above zero (positions sized to 10% target volatility) on the 9 SPDR sectors.
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 534
    family = "macd_trend"
    description = "Hold while MACD(12,26) is above its signal line and above zero (positions sized to 10% target volatility) on the 9 SPDR sectors."
    source = "Chong & Ng, 'Technical analysis and the London stock exchange: MACD and RSI rules' (AEL 2008) https://doi.org/10.1080/13504850600993598"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
