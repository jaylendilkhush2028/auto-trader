"""Backlog idea #519052 (absorption_regime). Generated from research/backlog.jsonl.

Measure how much of the movement of sectors, countries or asset classes is explained by one or two common forces. When that share jumps compared with its own past year, wait in Treasuries, gold, staples, utilities or cash; when it drops back, return to stocks, tech, small caps or 2x/3x ETFs | sprint 25 new category: n=126, top=2, fast=10, slow=126, enter=0.5, exit=0.0, risk_on=SMH, risk_off=XLU, trend=200, freq=M.
Why it might work: when risk sources are tightly coupled, a shock spreads through everything quickly, so the market is fragile even while prices still rise; the authors find most large US stock drawdowns were preceded by spikes in this ratio and that stocks did better after it fell sharply.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519052
    family = "absorption_regime"
    description = "Measure how much of the movement of sectors, countries or asset classes is explained by one or two common forces. When that share jumps compared with its own past year, wait in Treasuries, gold, staples, utilities or cash; when it drops back, return to stocks, tech, small caps or 2x/3x ETFs | sprint 25 new category: n=126, top=2, fast=10, slow=126, enter=0.5, exit=0.0, risk_on=SMH, risk_off=XLU, trend=200, freq=M."
    source = "Kritzman, Li, Page & Rigobon, 'Principal Components as a Measure of Systemic Risk' (Journal of Portfolio Management 2011) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1633027"
    symbols = ["SPY", "EFA", "EEM", "TLT", "GLD", "DBC", "SMH", "XLU"]
    trade_symbols = ["SMH", "XLU"]
    params = {'members': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC'], 'n': 126, 'top': 2, 'fast': 10, 'slow': 126, 'enter': 0.5, 'exit': 0.0, 'risk_on': 'SMH', 'risk_off': 'XLU', 'trend': 200, 'freq': 'M'}
    overlays = []
