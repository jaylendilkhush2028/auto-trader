"""Backlog idea #53561 (lead_lag). Generated from research/backlog.jsonl.

Hold XLK when high-yield credit rose over the last 40 days, else IEF With the breakeven overlay (categories 463-489) | variation: IEF -> SHY; add overlay market_trend; SHY -> IEF.
Why it might work: how a position is sized and exited can matter as much as the entry signal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53561
    family = "lead_lag"
    description = "Hold XLK when high-yield credit rose over the last 40 days, else IEF With the breakeven overlay (categories 463-489) | variation: IEF -> SHY; add overlay market_trend; SHY -> IEF."
    source = "see the rule's docstring"
    symbols = ["HYG", "XLK", "IEF", "SMH", "TQQQ", "SHY", "SPY"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['breakeven', 'market_trend']
