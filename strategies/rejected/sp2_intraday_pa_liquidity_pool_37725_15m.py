"""Backlog idea #37725 (intraday_pa_liquidity_pool, 15m bars). Generated from research/backlog.jsonl.

Equal highs/lows as liquidity pools (relative equal highs/lows, buy-side/sell-side liquidity). (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True} | sprint 2 (price_action_smc) variation: TQQQ -> UPRO; UPRO -> GLD.
Why it might work: large players need liquidity: sweeps of obvious highs/lows and fast one-sided moves show their positioning.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 37725
    rule = 'pa_liquidity_pool'
    symbols = ['GLD']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "Equal highs/lows as liquidity pools (relative equal highs/lows, buy-side/sell-side liquidity). (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True} | sprint 2 (price_action_smc) variation: TQQQ -> UPRO; UPRO -> GLD."
    source = 'see docstring'
