"""Backlog idea #372899 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the semis/SPY ratio is above its 50-day average: hold QQQ, else GLD | slight adjustment: n 50 -> 40; + atr filter exit.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372899
    family = "ratio_regime"
    description = "Risk-on when the semis/SPY ratio is above its 50-day average: hold QQQ, else GLD | slight adjustment: n 50 -> 40; + atr filter exit."
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["SMH", "SPY", "QQQ", "GLD"]
    trade_symbols = ["QQQ", "GLD"]
    params = {'num': 'SMH', 'den': 'SPY', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}
    overlays = ['atr_filter']
