"""Backlog idea #17852 (intraday_pa_liquidity_pool, 15m bars). Generated from research/backlog.jsonl.

Equal highs/lows as liquidity pools (relative equal highs/lows, buy-side/sell-side liquidity). (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True} | variation: SPY -> TQQQ.
Why it might work: large players need liquidity: sweeps of obvious highs/lows and fast one-sided moves show their positioning.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 17852
    rule = 'pa_liquidity_pool'
    symbols = ['TQQQ']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "Equal highs/lows as liquidity pools (relative equal highs/lows, buy-side/sell-side liquidity). (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True} | variation: SPY -> TQQQ."
    source = 'see docstring'
