"""Backlog idea #371265 (vol_of_vol_regime). Generated from research/backlog.jsonl.

Measure how unstable the market's volatility itself has been (volatility of volatility) and step out of, or scale down, stocks when that instability is unusually high for the period | slight adjustment: q 0.85 -> 0.68.
Why it might work: investors demand a premium for not knowing how risky stocks are; spikes in vol-of-vol come before lower returns and sharp sell-offs even when the level of volatility still looks normal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371265
    family = "vol_of_vol_regime"
    description = "Measure how unstable the market's volatility itself has been (volatility of volatility) and step out of, or scale down, stocks when that instability is unusually high for the period | slight adjustment: q 0.85 -> 0.68."
    source = "Baltussen, van Bekkum & van der Grient, 'Unknown unknowns: uncertainty about risk and stock returns' (JFQA 2018, cross-section; applied here to index timing); Huang, Schlag, Shaliastovich & Thimme, 'Volatility-of-volatility risk' (JFQA 2019) https://ideas.repec.org/a/cup/jfinqa/v53y2018i04p1615-1651_00.html"
    symbols = ["IWM", "QQQ", "TLT", "SPY"]
    trade_symbols = ["QQQ", "TLT"]
    params = {'gauge': 'IWM', 'risk_on': 'QQQ', 'risk_off': 'TLT', 'vol_n': 21, 'vv_n': 126, 'kind': 'cv', 'lookback': 756, 'q': 0.68, 'mode': 'rising', 'target': 1.5, 'trend': 100, 'freq': 'D'}
    overlays = ['vol_target']
