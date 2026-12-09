"""Backlog idea #4443 (xs_momentum_trend_gate). Generated from research/backlog.jsonl.

Top 2 of 6 global equity ETFs by 126-day return only while SPY is above its 200-day
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 4443
    family = "xs_momentum_trend_gate"
    description = "Top 2 of 6 global equity ETFs by 126-day return only while SPY is above its 200-day"
    source = "Daniel & Moskowitz, 'Momentum Crashes' (JFE 2016): avoid momentum in bear markets https://doi.org/10.1016/j.jfineco.2015.12.002"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ"]
    trade_symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ"]
    params = {'n': 126, 'top_k': 2, 'freq': 'M', 'risky': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ']}
    overlays = []
