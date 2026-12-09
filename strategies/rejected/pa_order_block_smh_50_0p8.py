"""Backlog idea #12799 (order_block). Generated from research/backlog.jsonl.

[8 Order block / 22 Unicorn with require_fvg] Last opposite candle before a displacement that breaks the n-bar range; buy the first return into it. On SMH (daily), settings {'n': 50, 'disp': 0.8}.
Why it might work: large players need liquidity: sweeps of obvious highs/lows and fast one-sided moves can show where they are positioned.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12799
    family = "order_block"
    description = "[8 Order block / 22 Unicorn with require_fvg] Last opposite candle before a displacement that breaks the n-bar range; buy the first return into it. On SMH (daily), settings {'n': 50, 'disp': 0.8}."
    source = "ICT (Michael Huddleston) mentorship concepts, mechanical definitions after LuxAlgo's concept library https://www.luxalgo.com/library/concept/breaker-block.md"
    symbols = ["SMH"]
    trade_symbols = []
    params = {'n': 50, 'disp': 0.8}
    overlays = []
