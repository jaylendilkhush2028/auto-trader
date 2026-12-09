"""Backlog idea #4248 (generalized_momentum). Generated from research/backlog.jsonl.

Keller FAA on SPY/QQQ/IWM/DIA: 126-day momentum, low vol, low correlation; top 3
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 4248
    family = "generalized_momentum"
    description = "Keller FAA on SPY/QQQ/IWM/DIA: 126-day momentum, low vol, low correlation; top 3"
    source = "Keller & van Putten, 'Generalized Momentum and Flexible Asset Allocation' (SSRN 2012) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2193735"
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    trade_symbols = []
    params = {'n': 126, 'top_k': 3}
    overlays = []
