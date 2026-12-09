"""Backlog idea #13041 (order_block). Generated from research/backlog.jsonl.

[8 Order block / 22 Unicorn with require_fvg] Last opposite candle before a displacement that breaks the n-bar range; buy the first return into it. On SPY (daily), settings {'short': True}.
Why it might work: large players need liquidity: sweeps of obvious highs/lows and fast one-sided moves can show where they are positioned.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 13041
    family = "order_block"
    description = "[8 Order block / 22 Unicorn with require_fvg] Last opposite candle before a displacement that breaks the n-bar range; buy the first return into it. On SPY (daily), settings {'short': True}."
    source = "ICT (Michael Huddleston) mentorship concepts, mechanical definitions after LuxAlgo's concept library https://www.luxalgo.com/library/concept/breaker-block.md"
    symbols = ["SPY"]
    trade_symbols = []
    params = {'short': True}
    overlays = []
