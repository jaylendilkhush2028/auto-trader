"""Backlog idea #667 (xs_momentum_trend_gate). Generated from research/backlog.jsonl.

Top 3 by 6-month return only while SPY is above its 200-day; else cash on 6 commodity ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 667
    family = "xs_momentum_trend_gate"
    description = "Top 3 by 6-month return only while SPY is above its 200-day; else cash on 6 commodity ETFs."
    source = "Daniel & Moskowitz, 'Momentum Crashes' (JFE 2016): avoid momentum in bear markets https://doi.org/10.1016/j.jfineco.2015.12.002"
    symbols = ["GLD", "SLV", "DBC", "USO", "DBA", "GDX", "SPY"]
    trade_symbols = ["GLD", "SLV", "DBC", "USO", "DBA", "GDX"]
    params = {'top_k': 2, 'risky': ['GLD', 'SLV', 'DBC', 'USO', 'DBA', 'GDX']}
    overlays = []
