"""Backlog idea #2800 (generalized_momentum). Generated from research/backlog.jsonl.

Keller FAA on 6 growth-heavy equity ETFs: 63-day momentum, low vol, low correlation; top 2
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2800
    family = "generalized_momentum"
    description = "Keller FAA on 6 growth-heavy equity ETFs: 63-day momentum, low vol, low correlation; top 2"
    source = "Keller & van Putten, 'Generalized Momentum and Flexible Asset Allocation' (SSRN 2012) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2193735"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM"]
    trade_symbols = []
    params = {'n': 63, 'top_k': 2}
    overlays = []
