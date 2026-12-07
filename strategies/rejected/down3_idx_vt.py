"""Backlog idea #7 (down_streak). Generated from research/backlog.jsonl.

Buy after 3 straight down closes above the 200-day, sell on the first up close (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 7
    family = "down_streak"
    description = "Buy after 3 straight down closes above the 200-day, sell on the first up close (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA."
    source = "Lo & MacKinlay (RFS 1990) short-horizon reversal; Connors consecutive-down-days rule https://doi.org/10.1093/rfs/3.2.175"
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
