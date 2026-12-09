"""Backlog idea #88333 (wf_model). Generated from research/backlog.jsonl.

[310-329, 340 Machine learning] Walk-forward scikit-learn classifiers on 12 price/volume features. On QQQ (daily), settings {'model': 'elastic_net'} | slight adjustment: thr default -> 0.88; + kelly exit.
Why it might work: a model fitted only to the past may find persistent structure that simple rules miss.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 88333
    family = "wf_model"
    description = "[310-329, 340 Machine learning] Walk-forward scikit-learn classifiers on 12 price/volume features. On QQQ (daily), settings {'model': 'elastic_net'} | slight adjustment: thr default -> 0.88; + kelly exit."
    source = "Gu, Kelly & Xiu, 'Empirical Asset Pricing via Machine Learning' (RFS 2020); Krauss, Do & Huck (EJOR 2017) https://doi.org/10.1093/rfs/hhaa009"
    symbols = ["QQQ"]
    trade_symbols = []
    params = {'model': 'elastic_net', 'min_train': 250, 'thr': 0.88}
    overlays = ['vol_target', 'kelly']
