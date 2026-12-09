"""Backlog idea #13038 (fvg_retrace). Generated from research/backlog.jsonl.

[7 Fair value gap] Buy the first retrace into a three-candle gap left by a strong move, stop below the gap, 2R target. On QQQ (daily), settings {'short': True}.
Why it might work: large players need liquidity: sweeps of obvious highs/lows and fast one-sided moves can show where they are positioned.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 13038
    family = "fvg_retrace"
    description = "[7 Fair value gap] Buy the first retrace into a three-candle gap left by a strong move, stop below the gap, 2R target. On QQQ (daily), settings {'short': True}."
    source = "ICT (Michael Huddleston) mentorship concepts, mechanical definitions after LuxAlgo's concept library https://www.luxalgo.com/library/concept/unicorn/"
    symbols = ["QQQ"]
    trade_symbols = []
    params = {'short': True}
    overlays = []
