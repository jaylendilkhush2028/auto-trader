"""Backlog idea #12937 (ichimoku). Generated from research/backlog.jsonl.

[19 Ichimoku] Close above the cloud, tenkan > kijun, lagging span confirms; exit below the kijun. On QQQ, XLK, SMH, XLY, XLV, IWM (daily), settings as published.
Why it might work: investors under-react and then herd, so trend and momentum readings of an indicator persist for a while.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12937
    family = "ichimoku"
    description = "[19 Ichimoku] Close above the cloud, tenkan > kijun, lagging span confirms; exit below the kijun. On QQQ, XLK, SMH, XLY, XLV, IWM (daily), settings as published."
    source = "Hosoda (1969); Patel, 'Trading with Ichimoku Clouds' (2010); Lim, Yanyali & Savidge, 'Do Ichimoku cloud charts work?' (J. Asset Mgmt 2016) https://doi.org/10.1057/jam.2016.1"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM"]
    trade_symbols = []
    params = {}
    overlays = []
