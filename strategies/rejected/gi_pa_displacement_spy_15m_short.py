"""Backlog idea #13376 (intraday_pa_displacement, 15m bars). Generated from research/backlog.jsonl.

[28 Displacement] Wide-range bar (> 1.5 ATR, body > 70%) entered in its direction for a few bars (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True}.
Why it might work: large players need liquidity: sweeps of obvious highs/lows and fast one-sided moves can show where they are positioned.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 13376
    rule = 'pa_displacement'
    symbols = ['SPY']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "[28 Displacement] Wide-range bar (> 1.5 ATR, body > 70%) entered in its direction for a few bars (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True}."
    source = "ICT (Michael Huddleston) mentorship concepts, mechanical definitions after LuxAlgo's concept library; Crabel (1990) wide-range bars https://www.luxalgo.com/library/concept/unicorn/"
