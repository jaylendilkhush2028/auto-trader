"""Backlog idea #12976 (premium_discount). Generated from research/backlog.jsonl.

[29 Premium/discount] In an uptrend buy in the discount part of the n-bar dealing range, sell in premium. On IWM (daily), settings {'n': 100, 'entry': 0.25}.
Why it might work: large players need liquidity: sweeps of obvious highs/lows and fast one-sided moves can show where they are positioned.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12976
    family = "premium_discount"
    description = "[29 Premium/discount] In an uptrend buy in the discount part of the n-bar dealing range, sell in premium. On IWM (daily), settings {'n': 100, 'entry': 0.25}."
    source = "ICT (Michael Huddleston) mentorship concepts, mechanical definitions after LuxAlgo's concept library https://www.luxalgo.com/library/concept/unicorn/"
    symbols = ["IWM"]
    trade_symbols = []
    params = {'n': 100, 'entry': 0.25}
    overlays = []
