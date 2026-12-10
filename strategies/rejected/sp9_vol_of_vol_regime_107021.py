"""Backlog idea #108806 (vol_of_vol_regime). Generated from research/backlog.jsonl.

Measure how unstable the market's volatility itself has been (volatility of volatility) and step out of, or scale down, stocks when that instability is unusually high for the period | sprint 9 new category: gauge=SPY, risk_on=TQQQ, risk_off=IEF, vol_n=10, vv_n=21, kind=cv, lookback=252, q=0.8, mode=rising, target=1.0, trend=0, freq=D.
Why it might work: investors demand a premium for not knowing how risky stocks are; spikes in vol-of-vol come before lower returns and sharp sell-offs even when the level of volatility still looks normal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 108806
    family = "vol_of_vol_regime"
    description = "Measure how unstable the market's volatility itself has been (volatility of volatility) and step out of, or scale down, stocks when that instability is unusually high for the period | sprint 9 new category: gauge=SPY, risk_on=TQQQ, risk_off=IEF, vol_n=10, vv_n=21, kind=cv, lookback=252, q=0.8, mode=rising, target=1.0, trend=0, freq=D."
    source = "Baltussen, van Bekkum & van der Grient, 'Unknown unknowns: uncertainty about risk and stock returns' (JFQA 2018, cross-section; applied here to index timing); Huang, Schlag, Shaliastovich & Thimme, 'Volatility-of-volatility risk' (JFQA 2019) https://ideas.repec.org/a/cup/jfinqa/v53y2018i04p1615-1651_00.html"
    symbols = ["SPY", "TQQQ", "IEF"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'vol_n': 10, 'vv_n': 21, 'kind': 'cv', 'lookback': 252, 'q': 0.8, 'mode': 'rising', 'target': 1.0, 'trend': 0, 'freq': 'D'}
    overlays = []
