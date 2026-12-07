"""Backlog idea #259 (xs_momentum_trend_gate). Generated from research/backlog.jsonl.

Top 3 by 6-month return only while SPY is above its 200-day; else cash on 10 industry ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 259
    family = "xs_momentum_trend_gate"
    description = "Top 3 by 6-month return only while SPY is above its 200-day; else cash on 10 industry ETFs."
    source = "Daniel & Moskowitz, 'Momentum Crashes' (JFE 2016): avoid momentum in bear markets https://doi.org/10.1016/j.jfineco.2015.12.002"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SPY"]
    trade_symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB"]
    params = {'risky': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB']}
    overlays = []
