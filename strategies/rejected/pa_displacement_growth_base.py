"""Backlog idea #12968 (displacement). Generated from research/backlog.jsonl.

[28 Displacement] Wide-range bar (> 1.5 ATR, body > 70%) entered in its direction for a few bars. On QQQ, XLK, SMH, XLY, XLV, IWM (daily), settings as published.
Why it might work: large players need liquidity: sweeps of obvious highs/lows and fast one-sided moves can show where they are positioned.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12968
    family = "displacement"
    description = "[28 Displacement] Wide-range bar (> 1.5 ATR, body > 70%) entered in its direction for a few bars. On QQQ, XLK, SMH, XLY, XLV, IWM (daily), settings as published."
    source = "ICT (Michael Huddleston) mentorship concepts, mechanical definitions after LuxAlgo's concept library; Crabel (1990) wide-range bars https://www.luxalgo.com/library/concept/unicorn/"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM"]
    trade_symbols = []
    params = {}
    overlays = []
