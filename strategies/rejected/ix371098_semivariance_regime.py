"""Backlog idea #371098 (semivariance_regime). Generated from research/backlog.jsonl.

Split recent market volatility into down-day ('bad') and up-day ('good') parts and step out of, or scale down, stocks when the bad part dominates, since that is the part that predicts more turbulence | slight adjustment: lookback 126 -> 202; + atr size exit.
Why it might work: bad (downside) volatility is far more persistent and predictive of future volatility than good volatility, so reacting to its share should dodge drawdowns earlier than total-volatility rules.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371098
    family = "semivariance_regime"
    description = "Split recent market volatility into down-day ('bad') and up-day ('good') parts and step out of, or scale down, stocks when the bad part dominates, since that is the part that predicts more turbulence | slight adjustment: lookback 126 -> 202; + atr size exit."
    source = "Patton & Sheppard, 'Good volatility, bad volatility: signed jumps and the persistence of volatility' (Review of Economics and Statistics 2015); Bollerslev, Li & Zhao (JFQA 2020) https://doi.org/10.1162/REST_a_00503"
    symbols = ["QQQ", "UPRO"]
    trade_symbols = ["UPRO"]
    params = {'gauge': 'QQQ', 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 10, 'lookback': 202, 'q': 0.75, 'mode': 'good_out', 'target': 0.15, 'trend': 100, 'freq': 'W'}
    overlays = ['atr_size']
