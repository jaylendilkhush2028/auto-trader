"""Backlog idea #371264 (anchor_52w). Generated from research/backlog.jsonl.

Market timing on the index's distance from its 52-week high: stay in stocks while the index sits near its 52-week high (discounted for nearness to its all-time high), step aside when it falls away | slight adjustment: + atr filter exit.
Why it might work: investors anchor on the 52-week high and under-react to good news near it, so nearness to the 52-week high predicts higher returns (nearness to the all-time high predicts lower ones).
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371264
    family = "anchor_52w"
    description = "Market timing on the index's distance from its 52-week high: stay in stocks while the index sits near its 52-week high (discounted for nearness to its all-time high), step aside when it falls away | slight adjustment: + atr filter exit."
    source = "Li & Yu, 'Investor attention, psychological anchors, and stock return predictability' (J. Financial Economics 2012) https://doi.org/10.1016/j.jfineco.2011.12.001"
    symbols = ["QQQ", "SMH", "TLT", "SPY"]
    trade_symbols = ["SMH", "TLT"]
    params = {'anchor': 'QQQ', 'risk_on': 'SMH', 'risk_off': 'TLT', 'window': 252, 'hist': 756, 'beta': 0.75, 'mode': 'level', 'freq': 'W', 'thr': 0.85}
    overlays = ['vol_target', 'atr_filter']
