"""Backlog idea #135360 (tug_of_war_regime). Generated from research/backlog.jsonl.

Split every day's market move into the overnight gap and the move during the session; hold stocks while the session (institutional) money is buying, and step to bonds when overnight gains keep getting sold during the day (a daily 'smart money index') | sprint 11 new category: gauge=SPY, risk_on=XLK, risk_off=TLT, n=21, mode=smi, ma=100, thr=0.005, trend=200, freq=D.
Why it might work: institutions do most of their trading during the session while news and retail orders land at the open, so intraday returns show the informed side's demand; overnight strength sold off intraday has marked distribution before declines.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 135360
    family = "tug_of_war_regime"
    description = "Split every day's market move into the overnight gap and the move during the session; hold stocks while the session (institutional) money is buying, and step to bonds when overnight gains keep getting sold during the day (a daily 'smart money index') | sprint 11 new category: gauge=SPY, risk_on=XLK, risk_off=TLT, n=21, mode=smi, ma=100, thr=0.005, trend=200, freq=D."
    source = "Lou, Polk & Skouras, 'A tug of war: Overnight versus intraday expected returns' (JFE 2019); Cliff, Cooper & Gulen, 'Return differences between trading and non-trading hours' (2008); Hays' Smart Money Index https://doi.org/10.1016/j.jfineco.2019.03.011"
    symbols = ["SPY", "XLK", "TLT"]
    trade_symbols = ["XLK", "TLT"]
    params = {'gauge': 'SPY', 'risk_on': 'XLK', 'risk_off': 'TLT', 'n': 21, 'mode': 'smi', 'ma': 100, 'thr': 0.005, 'trend': 200, 'freq': 'D'}
    overlays = []
