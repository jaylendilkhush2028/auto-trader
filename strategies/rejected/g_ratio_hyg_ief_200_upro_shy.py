"""Backlog idea #8498 (ratio_regime). Generated from research/backlog.jsonl.

Risk-on when the credit (HYG/IEF) ratio is above its 200-day average: hold UPRO, else SHY
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8498
    family = "ratio_regime"
    description = "Risk-on when the credit (HYG/IEF) ratio is above its 200-day average: hold UPRO, else SHY"
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["HYG", "IEF", "UPRO", "SHY"]
    trade_symbols = ["UPRO", "SHY"]
    params = {'num': 'HYG', 'den': 'IEF', 'n': 200, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}
    overlays = []
