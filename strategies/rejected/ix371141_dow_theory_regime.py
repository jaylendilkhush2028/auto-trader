"""Backlog idea #371141 (dow_theory_regime). Generated from research/backlog.jsonl.

Dow Theory: trust a market trend only when the industrials (DIA) and the transports (IYT) both confirm it with new highs or new lows; hold stocks in a confirmed bull market and step to bonds or cash once both averages confirm a bear market (or when they disagree, in the stricter mode) | slight adjustment: n 20 -> 16.
Why it might work: factories make goods and transport companies ship them, so a rally the transports refuse to confirm lacks real economic demand; Hamilton's Dow Theory calls beat buy-and-hold on a risk-adjusted basis over 1902-1929 when re-tested with modern methods.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371141
    family = "dow_theory_regime"
    description = "Dow Theory: trust a market trend only when the industrials (DIA) and the transports (IYT) both confirm it with new highs or new lows; hold stocks in a confirmed bull market and step to bonds or cash once both averages confirm a bear market (or when they disagree, in the stricter mode) | slight adjustment: n 20 -> 16."
    source = "Brown, Goetzmann & Kumar, 'The Dow Theory: William Peter Hamilton's Track Record Reconsidered' (Journal of Finance 1998); Hamilton, 'The Stock Market Barometer' (1922) https://doi.org/10.1111/0022-1082.00049"
    symbols = ["SPY", "IYT", "TQQQ", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'industrials': 'SPY', 'transports': 'IYT', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 16, 'mode': 'relative', 'ma': 150, 'trend': 0, 'freq': 'W'}
    overlays = []
