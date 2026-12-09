"""Backlog idea #74258 (semivariance_regime). Generated from research/backlog.jsonl.

Split recent market volatility into down-day ('bad') and up-day ('good') parts and step out of, or scale down, stocks when the bad part dominates, since that is the part that predicts more turbulence | sprint 7 new category: gauge=IWM, risk_on=TQQQ, risk_off=SHY, n=42, lookback=756, q=0.75, mode=switch, target=0.15, trend=200, freq=W.
Why it might work: bad (downside) volatility is far more persistent and predictive of future volatility than good volatility, so reacting to its share should dodge drawdowns earlier than total-volatility rules.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 74258
    family = "semivariance_regime"
    description = "Split recent market volatility into down-day ('bad') and up-day ('good') parts and step out of, or scale down, stocks when the bad part dominates, since that is the part that predicts more turbulence | sprint 7 new category: gauge=IWM, risk_on=TQQQ, risk_off=SHY, n=42, lookback=756, q=0.75, mode=switch, target=0.15, trend=200, freq=W."
    source = "Patton & Sheppard, 'Good volatility, bad volatility: signed jumps and the persistence of volatility' (Review of Economics and Statistics 2015); Bollerslev, Li & Zhao (JFQA 2020) https://doi.org/10.1162/REST_a_00503"
    symbols = ["IWM", "TQQQ", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 42, 'lookback': 756, 'q': 0.75, 'mode': 'switch', 'target': 0.15, 'trend': 200, 'freq': 'W'}
    overlays = []
