"""Backlog idea #12979 (premium_discount). Generated from research/backlog.jsonl.

[29 Premium/discount] In an uptrend buy in the discount part of the n-bar dealing range, sell in premium. On QQQ, XLK, SMH, XLY, XLV, IWM (daily), settings as published.
Why it might work: large players need liquidity: sweeps of obvious highs/lows and fast one-sided moves can show where they are positioned.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12979
    family = "premium_discount"
    description = "[29 Premium/discount] In an uptrend buy in the discount part of the n-bar dealing range, sell in premium. On QQQ, XLK, SMH, XLY, XLV, IWM (daily), settings as published."
    source = "ICT (Michael Huddleston) mentorship concepts, mechanical definitions after LuxAlgo's concept library https://www.luxalgo.com/library/concept/unicorn/"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM"]
    trade_symbols = []
    params = {}
    overlays = []
