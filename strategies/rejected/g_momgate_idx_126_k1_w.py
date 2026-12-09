"""Backlog idea #5290 (xs_momentum_trend_gate). Generated from research/backlog.jsonl.

Top 1 of SPY/QQQ/IWM/DIA by 126-day return only while SPY is above its 200-day
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5290
    family = "xs_momentum_trend_gate"
    description = "Top 1 of SPY/QQQ/IWM/DIA by 126-day return only while SPY is above its 200-day"
    source = "Daniel & Moskowitz, 'Momentum Crashes' (JFE 2016): avoid momentum in bear markets https://doi.org/10.1016/j.jfineco.2015.12.002"
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    trade_symbols = ["SPY", "QQQ", "IWM", "DIA"]
    params = {'n': 126, 'top_k': 1, 'freq': 'W', 'risky': ['SPY', 'QQQ', 'IWM', 'DIA']}
    overlays = []
