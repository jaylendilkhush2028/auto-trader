"""Backlog idea #420 (mid_month_payday). Generated from research/backlog.jsonl.

Hold around the 15th (semi-monthly payroll inflows) on SPY/QQQ/IWM/DIA.
Why it might work: predictable cash flows (payroll, rebalancing, options hedging, central bank news) move prices on known dates.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 420
    family = "mid_month_payday"
    description = "Hold around the 15th (semi-monthly payroll inflows) on SPY/QQQ/IWM/DIA."
    source = "Ogden, 'Turn-of-Month Evaluations of Liquid Profits and Stock Returns' (J. Finance 1990) https://doi.org/10.1111/j.1540-6261.1990.tb02427.x"
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    trade_symbols = []
    params = {}
    overlays = []
