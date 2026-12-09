"""Backlog idea #3980 (xs_momentum_trend_gate). Generated from research/backlog.jsonl.

Top 1 of 10 industry ETFs by 126-day return only while SPY is above its 200-day
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3980
    family = "xs_momentum_trend_gate"
    description = "Top 1 of 10 industry ETFs by 126-day return only while SPY is above its 200-day"
    source = "Daniel & Moskowitz, 'Momentum Crashes' (JFE 2016): avoid momentum in bear markets https://doi.org/10.1016/j.jfineco.2015.12.002"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SPY"]
    trade_symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB"]
    params = {'n': 126, 'top_k': 1, 'freq': 'M', 'risky': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB']}
    overlays = []
