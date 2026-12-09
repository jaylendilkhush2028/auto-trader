"""Backlog idea #5388 (xs_momentum_trend_gate). Generated from research/backlog.jsonl.

Top 2 of SPY/QQQ/IWM/DIA by 252-day return only while SPY is above its 200-day
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5388
    family = "xs_momentum_trend_gate"
    description = "Top 2 of SPY/QQQ/IWM/DIA by 252-day return only while SPY is above its 200-day"
    source = "Daniel & Moskowitz, 'Momentum Crashes' (JFE 2016): avoid momentum in bear markets https://doi.org/10.1016/j.jfineco.2015.12.002"
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    trade_symbols = ["SPY", "QQQ", "IWM", "DIA"]
    params = {'n': 252, 'top_k': 2, 'freq': 'M', 'risky': ['SPY', 'QQQ', 'IWM', 'DIA']}
    overlays = []
