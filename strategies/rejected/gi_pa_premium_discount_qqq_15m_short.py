"""Backlog idea #13385 (intraday_pa_premium_discount, 15m bars). Generated from research/backlog.jsonl.

[29 Premium/discount] In an uptrend buy in the discount part of the n-bar dealing range, sell in premium (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True}.
Why it might work: large players need liquidity: sweeps of obvious highs/lows and fast one-sided moves can show where they are positioned.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 13385
    rule = 'pa_premium_discount'
    symbols = ['QQQ']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "[29 Premium/discount] In an uptrend buy in the discount part of the n-bar dealing range, sell in premium (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True}."
    source = "ICT (Michael Huddleston) mentorship concepts, mechanical definitions after LuxAlgo's concept library https://www.luxalgo.com/library/concept/unicorn/"
