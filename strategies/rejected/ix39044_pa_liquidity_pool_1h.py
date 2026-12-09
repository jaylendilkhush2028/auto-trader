"""Backlog idea #39044 (intraday_pa_liquidity_pool, 1h bars). Generated from research/backlog.jsonl.

Equal highs/lows as liquidity pools (relative equal highs/lows, buy-side/sell-side liquidity). (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True} | common idea: 15m -> 1h bars.
Why it might work: large players need liquidity: sweeps of obvious highs/lows and fast one-sided moves show their positioning.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 39044
    rule = 'pa_liquidity_pool'
    symbols = ['GLD']
    timeframe = '1h'
    flat_overnight = True
    params = {'short': True}
    description = "Equal highs/lows as liquidity pools (relative equal highs/lows, buy-side/sell-side liquidity). (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True} | common idea: 15m -> 1h bars."
    source = 'see docstring'
