"""Backlog idea #43166 (autocorr_switch). Generated from research/backlog.jsonl.

Measure whether the index has lately been trending or snapping back (variance ratio / autocorrelation of its daily returns) and switch rules to match: follow the trend in trending spells, buy dips in mean-reverting spells | sprint 3 new category: anchor=DIA, risk_on=SSO, risk_off=TLT, stat=vr, n=252, band=0.02, trend_n=100, rev_n=1, neutral=on, freq=W, k=10.
Why it might work: return predictability comes and goes (adaptive markets): the sign and size of serial correlation in US stocks shift with market conditions, so one fixed rule (trend or reversal) is wrong half the time.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43166
    family = "autocorr_switch"
    description = "Measure whether the index has lately been trending or snapping back (variance ratio / autocorrelation of its daily returns) and switch rules to match: follow the trend in trending spells, buy dips in mean-reverting spells | sprint 3 new category: anchor=DIA, risk_on=SSO, risk_off=TLT, stat=vr, n=252, band=0.02, trend_n=100, rev_n=1, neutral=on, freq=W, k=10."
    source = "Kim, Shamsuddin & Lim, 'Stock return predictability and the adaptive markets hypothesis: evidence from century-long U.S. data' (J. Empirical Finance 2011); Lo & MacKinlay (1988) variance ratio https://ideas.repec.org/a/eee/empfin/v18y2011i5p868-879.html"
    symbols = ["DIA", "SSO", "TLT"]
    trade_symbols = ["SSO", "TLT"]
    params = {'anchor': 'DIA', 'risk_on': 'SSO', 'risk_off': 'TLT', 'stat': 'vr', 'n': 252, 'band': 0.02, 'trend_n': 100, 'rev_n': 1, 'neutral': 'on', 'freq': 'W', 'k': 10}
    overlays = []
