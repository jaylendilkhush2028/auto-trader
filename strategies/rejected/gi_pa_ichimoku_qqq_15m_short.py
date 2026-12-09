"""Backlog idea #13367 (intraday_pa_ichimoku, 15m bars). Generated from research/backlog.jsonl.

[19 Ichimoku] Close above the cloud, tenkan > kijun, lagging span confirms; exit below the kijun (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True}.
Why it might work: investors under-react and then herd, so trend and momentum readings of an indicator persist for a while.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 13367
    rule = 'pa_ichimoku'
    symbols = ['QQQ']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "[19 Ichimoku] Close above the cloud, tenkan > kijun, lagging span confirms; exit below the kijun (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True}."
    source = "Hosoda (1969); Patel, 'Trading with Ichimoku Clouds' (2010); Lim, Yanyali & Savidge, 'Do Ichimoku cloud charts work?' (J. Asset Mgmt 2016) https://doi.org/10.1057/jam.2016.1"
