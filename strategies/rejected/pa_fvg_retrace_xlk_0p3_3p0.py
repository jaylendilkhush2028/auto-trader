"""Backlog idea #12782 (fvg_retrace). Generated from research/backlog.jsonl.

[7 Fair value gap] Buy the first retrace into a three-candle gap left by a strong move, stop below the gap, 2R target. On XLK (daily), settings {'min_gap': 0.3, 'rr': 3.0}.
Why it might work: large players need liquidity: sweeps of obvious highs/lows and fast one-sided moves can show where they are positioned.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12782
    family = "fvg_retrace"
    description = "[7 Fair value gap] Buy the first retrace into a three-candle gap left by a strong move, stop below the gap, 2R target. On XLK (daily), settings {'min_gap': 0.3, 'rr': 3.0}."
    source = "ICT (Michael Huddleston) mentorship concepts, mechanical definitions after LuxAlgo's concept library https://www.luxalgo.com/library/concept/unicorn/"
    symbols = ["XLK"]
    trade_symbols = []
    params = {'min_gap': 0.3, 'rr': 3.0}
    overlays = []
