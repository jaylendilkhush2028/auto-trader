"""Backlog idea #16635 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the industrials/utilities (XLI/XLU) ratio is above its 50-day average: hold QQQ, else IEF on . With the chandelier overlay (categories 463-489).
Why it might work: how a position is sized and exited can matter as much as the entry signal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 16635
    family = "ratio_regime"
    description = "Risk-on when the industrials/utilities (XLI/XLU) ratio is above its 50-day average: hold QQQ, else IEF on . With the chandelier overlay (categories 463-489)."
    source = "Estrella & Mishkin (1998) yield curve; Gilchrist & Zakrajsek (AER 2012) credit spreads https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["XLI", "XLU", "QQQ", "IEF"]
    trade_symbols = ["QQQ", "IEF"]
    params = {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}
    overlays = ['chandelier']
