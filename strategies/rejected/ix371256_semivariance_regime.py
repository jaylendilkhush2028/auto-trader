"""Backlog idea #371256 (semivariance_regime). Generated from research/backlog.jsonl.

Split recent market volatility into down-day ('bad') and up-day ('good') parts and step out of, or scale down, stocks when the bad part dominates, since that is the part that predicts more turbulence | slight adjustment: lookback 126 -> 158; + crash vol exit.
Why it might work: bad (downside) volatility is far more persistent and predictive of future volatility than good volatility, so reacting to its share should dodge drawdowns earlier than total-volatility rules.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371256
    family = "semivariance_regime"
    description = "Split recent market volatility into down-day ('bad') and up-day ('good') parts and step out of, or scale down, stocks when the bad part dominates, since that is the part that predicts more turbulence | slight adjustment: lookback 126 -> 158; + crash vol exit."
    source = "Patton & Sheppard, 'Good volatility, bad volatility: signed jumps and the persistence of volatility' (Review of Economics and Statistics 2015); Bollerslev, Li & Zhao (JFQA 2020) https://doi.org/10.1162/REST_a_00503"
    symbols = ["QQQ", "DIA", "GLD"]
    trade_symbols = ["DIA", "GLD"]
    params = {'gauge': 'QQQ', 'risk_on': 'DIA', 'risk_off': 'GLD', 'n': 42, 'lookback': 158, 'q': 0.6, 'mode': 'switch', 'target': 0.12, 'trend': 50, 'freq': 'D'}
    overlays = ['crash_vol']
