"""Backlog idea #234 (fomc_cycle). Generated from research/backlog.jsonl.

Hold only in even weeks (0, 2, 4, 6) of the FOMC meeting cycle on SPY/QQQ/IWM/DIA.
Why it might work: predictable cash flows (payroll, rebalancing, options hedging, central bank news) move prices on known dates.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 234
    family = "fomc_cycle"
    description = "Hold only in even weeks (0, 2, 4, 6) of the FOMC meeting cycle on SPY/QQQ/IWM/DIA."
    source = "Cieslak, Morse & Vissing-Jorgensen, 'Stock Returns over the FOMC Cycle' (J. Finance 2019) https://doi.org/10.1111/jofi.12818"
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    trade_symbols = []
    params = {}
    overlays = []
