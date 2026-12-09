"""Backlog idea #13289 (intraday_pa_trendline, 15m bars). Generated from research/backlog.jsonl.

[4 Trendline] Lines through the last two confirmed swing points; trade the break of a falling line or a bounce off a rising one (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True}.
Why it might work: orders cluster at visible highs, lows and zones (stops, limit orders, breakout entries), so price tends to react there.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 13289
    rule = 'pa_trendline'
    symbols = ['QQQ']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "[4 Trendline] Lines through the last two confirmed swing points; trade the break of a falling line or a bounce off a rising one (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True}."
    source = "Lo, Mamaysky & Wang, 'Foundations of Technical Analysis' (J. Finance 2000): algorithmic pattern detection https://doi.org/10.1111/0022-1082.00265"
