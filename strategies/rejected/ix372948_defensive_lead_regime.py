"""Backlog idea #372948 (defensive_lead_regime). Generated from research/backlog.jsonl.

Compare a defensive ETF (utilities XLU, staples XLP, Treasuries TLT/IEF or gold) with the market (SPY, IWM, QQQ or XLK) over the last 1 to 26 weeks. While the defensive one is ahead, wait in Treasuries, staples, utilities, gold or cash; while the market leads, hold stocks, tech, small caps, foreign or 2x/3x ETFs. Variants need one or both of two defensive leaders | slight adjustment: n 40 -> 32.
Why it might work: utilities are bond-like and rate-sensitive, so money rotating into them ahead of the market signals falling rate expectations and rising caution among informed investors; Gayed and Bilello find volatility and extreme down days cluster after utilities lead (1926-2013), and a weekly rotation on that signal beat buy-and-hold with lower drawdowns.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372948
    family = "defensive_lead_regime"
    description = "Compare a defensive ETF (utilities XLU, staples XLP, Treasuries TLT/IEF or gold) with the market (SPY, IWM, QQQ or XLK) over the last 1 to 26 weeks. While the defensive one is ahead, wait in Treasuries, staples, utilities, gold or cash; while the market leads, hold stocks, tech, small caps, foreign or 2x/3x ETFs. Variants need one or both of two defensive leaders | slight adjustment: n 40 -> 32."
    source = "Gayed & Bilello, 'An Intermarket Approach to Beta Rotation: The Strategy, Signal and Power of Utilities' (2014 Charles H. Dow Award, CMT Association) https://content.cmtassociation.org/a/an-intermarket-approach-to-beta-rotation"
    symbols = ["QQQ", "XLP", "XLU", "UPRO"]
    trade_symbols = ["UPRO", "XLU"]
    params = {'leader': 'XLP', 'market': 'QQQ', 'n': 32, 'smooth': 1, 'margin': 0.01, 'leader2': 'XLU', 'combine': 'any', 'risk_on': 'UPRO', 'risk_off': 'XLU', 'trend': 0, 'freq': 'W'}
    overlays = []
