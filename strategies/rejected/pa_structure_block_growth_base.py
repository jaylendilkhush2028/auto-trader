"""Backlog idea #12819 (structure_block). Generated from research/backlog.jsonl.

[26 Breaker / 27 Mitigation / 22 Unicorn] Block from the swing before a structure break: breaker if that swing swept the prior one, mitigation if it failed; buy the return. On QQQ, XLK, SMH, XLY, XLV, IWM (daily), settings as published.
Why it might work: large players need liquidity: sweeps of obvious highs/lows and fast one-sided moves can show where they are positioned.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12819
    family = "structure_block"
    description = "[26 Breaker / 27 Mitigation / 22 Unicorn] Block from the swing before a structure break: breaker if that swing swept the prior one, mitigation if it failed; buy the return. On QQQ, XLK, SMH, XLY, XLV, IWM (daily), settings as published."
    source = "ICT (Michael Huddleston) mentorship concepts, mechanical definitions after LuxAlgo's concept library https://www.luxalgo.com/library/concept/mitigation-block/"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM"]
    trade_symbols = []
    params = {}
    overlays = []
