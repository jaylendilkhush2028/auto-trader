"""Backlog idea #371142 (metal_fear_regime). Generated from research/backlog.jsonl.

Track gold's price against silver (GLD or IAU vs SLV). When gold is unusually expensive versus silver for the last 3 months to 3 years (fear is priced in), hold stocks, tech, small caps, foreign or 2x ETFs; when it is unusually cheap (complacency), wait in Treasuries, staples, utilities or cash. A trend variant steps aside while the ratio is rising | slight adjustment: n 756 -> 605; + breakeven exit.
Why it might work: gold is a pure safe haven while silver is half an industrial metal, so their ratio reads how much disaster risk investors are paying to avoid; Huang and Kilic show a high gold-to-platinum ratio predicts higher stock returns (fear premium earned later), in and out of sample, beyond the usual predictors, and silver is the liquid ETF stand-in for the industrial metal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371142
    family = "metal_fear_regime"
    description = "Track gold's price against silver (GLD or IAU vs SLV). When gold is unusually expensive versus silver for the last 3 months to 3 years (fear is priced in), hold stocks, tech, small caps, foreign or 2x ETFs; when it is unusually cheap (complacency), wait in Treasuries, staples, utilities or cash. A trend variant steps aside while the ratio is rising | slight adjustment: n 756 -> 605; + breakeven exit."
    source = "Huang & Kilic, 'Gold, platinum, and expected stock returns' (Journal of Financial Economics, 2019) https://doi.org/10.1016/j.jfineco.2018.11.004"
    symbols = ["GLD", "SLV", "SSO", "XLU"]
    trade_symbols = ["SSO", "XLU"]
    params = {'fear': 'GLD', 'industrial': 'SLV', 'n': 605, 'mode': 'trend', 'hi': 0.6, 'lo': 0.3, 'risk_on': 'SSO', 'risk_off': 'XLU', 'trend': 100, 'freq': 'W'}
    overlays = ['breakeven']
