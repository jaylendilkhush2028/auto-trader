"""Backlog idea #10905 (intraday_overnight_hold, 1h bars). Generated from research/backlog.jsonl.

Overnight drift: buy for the last bar of the day, sell at the next open. UPRO on 1h bars, settings as published.
Why it might work: equity gains have come mostly overnight while intraday returns are near zero.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 10905
    rule = 'overnight_hold'
    symbols = ['UPRO']
    timeframe = '1h'
    flat_overnight = False
    params = {}
    description = 'Overnight drift: buy for the last bar of the day, sell at the next open. UPRO on 1h bars, settings as published.'
    source = "Cliff, Cooper & Gulen, 'Return Differences between Trading and Non-trading Hours' (2008); Lou, Polk & Skouras, 'A tug of war: Overnight versus intraday expected returns', JFE 2019 https://doi.org/10.1016/j.jfineco.2019.03.011"
