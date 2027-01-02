"""Backlog idea #518910 (absorption_regime). Generated from research/backlog.jsonl.

Measure how much of the movement of sectors, countries or asset classes is explained by one or two common forces. When that share jumps compared with its own past year, wait in Treasuries, gold, staples, utilities or cash; when it drops back, return to stocks, tech, small caps or 2x/3x ETFs | sprint 25 new category: n=126, top=2, fast=10, slow=252, enter=1.5, exit=-0.5, risk_on=UPRO, risk_off=XLU, trend=0, freq=M.
Why it might work: when risk sources are tightly coupled, a shock spreads through everything quickly, so the market is fragile even while prices still rise; the authors find most large US stock drawdowns were preceded by spikes in this ratio and that stocks did better after it fell sharply.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 518910
    family = "absorption_regime"
    description = "Measure how much of the movement of sectors, countries or asset classes is explained by one or two common forces. When that share jumps compared with its own past year, wait in Treasuries, gold, staples, utilities or cash; when it drops back, return to stocks, tech, small caps or 2x/3x ETFs | sprint 25 new category: n=126, top=2, fast=10, slow=252, enter=1.5, exit=-0.5, risk_on=UPRO, risk_off=XLU, trend=0, freq=M."
    source = "Kritzman, Li, Page & Rigobon, 'Principal Components as a Measure of Systemic Risk' (Journal of Portfolio Management 2011) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1633027"
    symbols = ["SPY", "IWM", "HYG", "LQD", "TLT", "UPRO", "XLU"]
    trade_symbols = ["UPRO", "XLU"]
    params = {'members': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT'], 'n': 126, 'top': 2, 'fast': 10, 'slow': 252, 'enter': 1.5, 'exit': -0.5, 'risk_on': 'UPRO', 'risk_off': 'XLU', 'trend': 0, 'freq': 'M'}
    overlays = []
