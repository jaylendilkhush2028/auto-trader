"""Backlog idea #374669 (anchor_52w). Generated from research/backlog.jsonl.

Market timing on the index's distance from its 52-week high: stay in stocks while the index sits near its 52-week high (discounted for nearness to its all-time high), step aside when it falls away | slight adjustment: beta 0.5 -> 0.3; + vol target exit.
Why it might work: investors anchor on the 52-week high and under-react to good news near it, so nearness to the 52-week high predicts higher returns (nearness to the all-time high predicts lower ones).
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374669
    family = "anchor_52w"
    description = "Market timing on the index's distance from its 52-week high: stay in stocks while the index sits near its 52-week high (discounted for nearness to its all-time high), step aside when it falls away | slight adjustment: beta 0.5 -> 0.3; + vol target exit."
    source = "Li & Yu, 'Investor attention, psychological anchors, and stock return predictability' (J. Financial Economics 2012) https://doi.org/10.1016/j.jfineco.2011.12.001"
    symbols = ["IWM", "SSO", "IEF"]
    trade_symbols = ["SSO", "IEF"]
    params = {'anchor': 'IWM', 'risk_on': 'SSO', 'risk_off': 'IEF', 'window': 378, 'hist': 756, 'beta': 0.3, 'mode': 'rank', 'freq': 'W', 'lookback': 252, 'q': 0.2}
    overlays = ['vol_target']
