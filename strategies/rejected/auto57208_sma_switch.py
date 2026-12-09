"""Backlog idea #57208 (sma_switch). Generated from research/backlog.jsonl.

Hold TQQQ while QQQ closes above its 150-day average, else IEF (leverage rotation) | variation: add overlay vol_target; IEF -> SHY; drop overlay vol_target.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57208
    family = "sma_switch"
    description = "Hold TQQQ while QQQ closes above its 150-day average, else IEF (leverage rotation) | variation: add overlay vol_target; IEF -> SHY; drop overlay vol_target."
    source = "Gayed & Bilello, 'Leverage for the Long Run' (Dow Award 2016) https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/"
    symbols = ["QQQ", "TQQQ", "IEF", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}
    overlays = []
