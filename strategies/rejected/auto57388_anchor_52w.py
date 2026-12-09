"""Backlog idea #57388 (anchor_52w). Generated from research/backlog.jsonl.

Market timing on the index's distance from its 52-week high: stay in stocks while the index sits near its 52-week high (discounted for nearness to its all-time high), step aside when it falls away | variation: TLT -> SHY; SHY -> GLD.
Why it might work: investors anchor on the 52-week high and under-react to good news near it, so nearness to the 52-week high predicts higher returns (nearness to the all-time high predicts lower ones).
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57388
    family = "anchor_52w"
    description = "Market timing on the index's distance from its 52-week high: stay in stocks while the index sits near its 52-week high (discounted for nearness to its all-time high), step aside when it falls away | variation: TLT -> SHY; SHY -> GLD."
    source = "Li & Yu, 'Investor attention, psychological anchors, and stock return predictability' (J. Financial Economics 2012) https://doi.org/10.1016/j.jfineco.2011.12.001"
    symbols = ["QQQ", "TQQQ", "TLT", "SHY", "GLD"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'anchor': 'QQQ', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'window': 126, 'hist': 756, 'beta': 1.0, 'mode': 'level', 'freq': 'D', 'thr': 0.9}
    overlays = []
