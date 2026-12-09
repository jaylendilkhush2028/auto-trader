"""Backlog idea #13310 (intraday_pa_order_block, 15m bars). Generated from research/backlog.jsonl.

[8 Order block / 22 Unicorn with require_fvg] Last opposite candle before a displacement that breaks the n-bar range; buy the first return into it (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True}.
Why it might work: large players need liquidity: sweeps of obvious highs/lows and fast one-sided moves can show where they are positioned.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 13310
    rule = 'pa_order_block'
    symbols = ['SPY']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "[8 Order block / 22 Unicorn with require_fvg] Last opposite candle before a displacement that breaks the n-bar range; buy the first return into it (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True}."
    source = "ICT (Michael Huddleston) mentorship concepts, mechanical definitions after LuxAlgo's concept library https://www.luxalgo.com/library/concept/breaker-block.md"
