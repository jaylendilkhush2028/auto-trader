"""Backlog idea #546 (xs_momentum_trend_gate). Generated from research/backlog.jsonl.

Top 3 by 6-month return only while SPY is above its 200-day; else cash on 8 bond ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 546
    family = "xs_momentum_trend_gate"
    description = "Top 3 by 6-month return only while SPY is above its 200-day; else cash on 8 bond ETFs."
    source = "Daniel & Moskowitz, 'Momentum Crashes' (JFE 2016): avoid momentum in bear markets https://doi.org/10.1016/j.jfineco.2015.12.002"
    symbols = ["TLT", "IEF", "SHY", "LQD", "HYG", "TIP", "AGG", "EMB", "SPY"]
    trade_symbols = ["TLT", "IEF", "SHY", "LQD", "HYG", "TIP", "AGG", "EMB"]
    params = {'risky': ['TLT', 'IEF', 'SHY', 'LQD', 'HYG', 'TIP', 'AGG', 'EMB']}
    overlays = []
