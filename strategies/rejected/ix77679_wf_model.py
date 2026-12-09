"""Backlog idea #77679 (wf_model). Generated from research/backlog.jsonl.

[310-329, 340 Machine learning] Walk-forward scikit-learn classifiers on 12 price/volume features. On SPY (daily), settings {'model': 'elastic_net'} | slight adjustment: market UPRO -> SPY; + time exit exit.
Why it might work: a model fitted only to the past may find persistent structure that simple rules miss.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 77679
    family = "wf_model"
    description = "[310-329, 340 Machine learning] Walk-forward scikit-learn classifiers on 12 price/volume features. On SPY (daily), settings {'model': 'elastic_net'} | slight adjustment: market UPRO -> SPY; + time exit exit."
    source = "Gu, Kelly & Xiu, 'Empirical Asset Pricing via Machine Learning' (RFS 2020); Krauss, Do & Huck (EJOR 2017) https://doi.org/10.1093/rfs/hhaa009"
    symbols = ["SPY"]
    trade_symbols = []
    params = {'model': 'elastic_net'}
    overlays = ['crash_vol', 'market_trend', 'time_exit']
