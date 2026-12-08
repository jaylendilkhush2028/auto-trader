"""Backlog idea #1856 (xs_low_max). Generated from research/backlog.jsonl.

Hold the 3 lowest-MAX ETFs (smallest best day last month), monthly (only while SPY is above its 200-day) on a 10-ETF multi-asset set.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1856
    family = "xs_low_max"
    description = "Hold the 3 lowest-MAX ETFs (smallest best day last month), monthly (only while SPY is above its 200-day) on a 10-ETF multi-asset set."
    source = "Bali, Cakici & Whitelaw, 'Maxing Out: Stocks as Lotteries and the Cross-Section of Expected Returns' (JFE 2011) https://econpapers.repec.org/RePEc:eee:jfinec:v:99:y:2011:i:2:p:427-446"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF"]
    trade_symbols = []
    params = {}
    overlays = ['market_trend']
