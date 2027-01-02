"""Backlog idea #519071 (absorption_regime). Generated from research/backlog.jsonl.

Measure how much of the movement of sectors, countries or asset classes is explained by one or two common forces. When that share jumps compared with its own past year, wait in Treasuries, gold, staples, utilities or cash; when it drops back, return to stocks, tech, small caps or 2x/3x ETFs | sprint 25 new category: n=126, top=1, fast=15, slow=504, enter=0.75, exit=0.0, risk_on=QLD, risk_off=XLU, trend=200, freq=D.
Why it might work: when risk sources are tightly coupled, a shock spreads through everything quickly, so the market is fragile even while prices still rise; the authors find most large US stock drawdowns were preceded by spikes in this ratio and that stocks did better after it fell sharply.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519071
    family = "absorption_regime"
    description = "Measure how much of the movement of sectors, countries or asset classes is explained by one or two common forces. When that share jumps compared with its own past year, wait in Treasuries, gold, staples, utilities or cash; when it drops back, return to stocks, tech, small caps or 2x/3x ETFs | sprint 25 new category: n=126, top=1, fast=15, slow=504, enter=0.75, exit=0.0, risk_on=QLD, risk_off=XLU, trend=200, freq=D."
    source = "Kritzman, Li, Page & Rigobon, 'Principal Components as a Measure of Systemic Risk' (Journal of Portfolio Management 2011) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1633027"
    symbols = ["SPY", "IWM", "EFA", "EEM", "QLD", "XLU"]
    trade_symbols = ["QLD", "XLU"]
    params = {'members': ['SPY', 'IWM', 'EFA', 'EEM'], 'n': 126, 'top': 1, 'fast': 15, 'slow': 504, 'enter': 0.75, 'exit': 0.0, 'risk_on': 'QLD', 'risk_off': 'XLU', 'trend': 200, 'freq': 'D'}
    overlays = []
