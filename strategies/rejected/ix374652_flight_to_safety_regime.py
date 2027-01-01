"""Backlog idea #374652 (flight_to_safety_regime). Generated from research/backlog.jsonl.

Count 'flight to safety' days: stocks (SPY, QQQ or IWM) fall sharply on the same day Treasuries or gold rally sharply. After a cluster of them in the last 1 week to 3 months, step out of stocks, tech, small caps, developed markets or 2x ETFs into Treasuries, gold, staples or cash; go back once the cluster fades | slight adjustment: + atr size exit.
Why it might work: a flight to safety is investors dumping risk all at once, which happens only in real stress; the episodes cluster, come with jumps in volatility and drops in sentiment, and stocks keep doing worse than bonds while they last, so a joint stock-down/haven-up count is a sharper stress gauge than price trend or volatility alone.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374652
    family = "flight_to_safety_regime"
    description = "Count 'flight to safety' days: stocks (SPY, QQQ or IWM) fall sharply on the same day Treasuries or gold rally sharply. After a cluster of them in the last 1 week to 3 months, step out of stocks, tech, small caps, developed markets or 2x ETFs into Treasuries, gold, staples or cash; go back once the cluster fades | slight adjustment: + atr size exit."
    source = "Baele, Bekaert, Inghelbrecht & Wei, 'Flights to Safety' (RFS 2020); Baur & Lucey, 'Is Gold a Hedge or a Safe Haven?' (Financial Review 2010) https://www.nber.org/papers/w19095"
    symbols = ["IEF", "SPY", "QLD"]
    trade_symbols = ["QLD", "IEF"]
    params = {'stock': 'SPY', 'haven': 'IEF', 'risk_on': 'QLD', 'risk_off': 'IEF', 'z': 0.5, 'vol': 252, 'n': 21, 'k': 2, 'trend': 0, 'freq': 'D'}
    overlays = ['atr_size']
