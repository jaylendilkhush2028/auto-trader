"""Backlog idea #371159 (policy_stance_regime). Generated from research/backlog.jsonl.

Read whether the market expects the Fed to tighten (2-year Treasuries falling against T-bills, or the yield curve flattening from the front end): hold US stocks, tech, small caps, financials or 2x ETFs while money is easy or steady, and wait in short bonds, T-bills, gold, staples, utilities or cash while tightening is unusually strong | slight adjustment: lookback 504 -> 630; + vol target exit.
Why it might work: tighter money raises discount rates and cuts credit and earnings growth, so US stock returns have been much higher in expansive than in restrictive Fed regimes (in the US and abroad), and the 2-year yield moves ahead of the Fed's own rate changes, so ETF prices catch the turn early.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371159
    family = "policy_stance_regime"
    description = "Read whether the market expects the Fed to tighten (2-year Treasuries falling against T-bills, or the yield curve flattening from the front end): hold US stocks, tech, small caps, financials or 2x ETFs while money is easy or steady, and wait in short bonds, T-bills, gold, staples, utilities or cash while tightening is unusually strong | slight adjustment: lookback 504 -> 630; + vol target exit."
    source = "Jensen, Mercer & Johnson, 'Business Conditions, Monetary Conditions, and Expected Security Returns' (JFE 1996); Conover, Jensen & Johnson, 'Monetary Environments and International Stock Returns' (JBF 1999); Estrella & Mishkin, 'The Yield Curve as a Predictor of US Recessions' (NY Fed 1996) https://doi.org/10.1016/0304-405X(95)00862-9"
    symbols = ["SHY", "BIL", "QQQ", "GLD"]
    trade_symbols = ["QQQ", "GLD"]
    params = {'gauge': 'front', 'risk_on': 'QQQ', 'risk_off': 'GLD', 'n': 42, 'signal': 'pct', 'thr': 0.1, 'lookback': 630, 'scale': False, 'trend': 100, 'freq': 'D'}
    overlays = ['vol_target']
