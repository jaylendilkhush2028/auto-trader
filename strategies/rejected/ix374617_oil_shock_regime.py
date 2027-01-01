"""Backlog idea #374617 (oil_shock_regime). Generated from research/backlog.jsonl.

Watch the oil price (USO): after an unusually large rise over the last 1 week to 6 months, step out of US stocks, tech, small caps, discretionary, industrials, developed markets or 2x ETFs into Treasuries, gold, staples, utilities or cash; hold them again once oil calms or falls | slight adjustment: lookback 756 -> 1210.
Why it might work: oil is a cost for most of the economy, but investors are slow to work out what an oil move means for earnings, so stock markets react to oil news with a lag of weeks: rising oil predicts lower and falling oil higher stock returns, in the US and in most of 48 countries, out of sample.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374617
    family = "oil_shock_regime"
    description = "Watch the oil price (USO): after an unusually large rise over the last 1 week to 6 months, step out of US stocks, tech, small caps, discretionary, industrials, developed markets or 2x ETFs into Treasuries, gold, staples, utilities or cash; hold them again once oil calms or falls | slight adjustment: lookback 756 -> 1210."
    source = "Driesprong, Jacobsen & Maat, 'Striking Oil: Another Puzzle?' (JFE 2008); Narayan & Sharma, 'New Evidence on Oil Price and Firm Returns' (JBF 2011) https://doi.org/10.1016/j.jfineco.2007.07.008"
    symbols = ["USO", "XLY", "IEF"]
    trade_symbols = ["XLY", "IEF"]
    params = {'oil': 'USO', 'risk_on': 'XLY', 'risk_off': 'IEF', 'n': 10, 'skip': 0, 'signal': 'pct', 'thr': 0.4, 'lookback': 1210, 'scale': False, 'trend': 0, 'freq': 'M'}
    overlays = []
