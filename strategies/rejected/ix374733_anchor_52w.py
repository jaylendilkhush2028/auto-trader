"""Backlog idea #374733 (anchor_52w). Generated from research/backlog.jsonl.

Market timing on the index's distance from its 52-week high: stay in stocks while the index sits near its 52-week high (discounted for nearness to its all-time high), step aside when it falls away | slight adjustment: + market trend exit.
Why it might work: investors anchor on the 52-week high and under-react to good news near it, so nearness to the 52-week high predicts higher returns (nearness to the all-time high predicts lower ones).
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374733
    family = "anchor_52w"
    description = "Market timing on the index's distance from its 52-week high: stay in stocks while the index sits near its 52-week high (discounted for nearness to its all-time high), step aside when it falls away | slight adjustment: + market trend exit."
    source = "Li & Yu, 'Investor attention, psychological anchors, and stock return predictability' (J. Financial Economics 2012) https://doi.org/10.1016/j.jfineco.2011.12.001"
    symbols = ["QQQ", "IEF"]
    trade_symbols = ["QQQ", "IEF"]
    params = {'anchor': 'QQQ', 'risk_on': 'QQQ', 'risk_off': 'IEF', 'window': 378, 'hist': 756, 'beta': 0.75, 'mode': 'level', 'freq': 'D', 'thr': 0.85}
    overlays = ['market_trend']
