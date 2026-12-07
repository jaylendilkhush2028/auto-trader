"""Backlog idea #287 (xs_residual_momentum). Generated from research/backlog.jsonl.

Hold the top 3 by 12-month SPY-residual momentum / residual vol, monthly (only while SPY is above its 200-day) on the 9 SPDR sectors.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 287
    family = "xs_residual_momentum"
    description = "Hold the top 3 by 12-month SPY-residual momentum / residual vol, monthly (only while SPY is above its 200-day) on the 9 SPDR sectors."
    source = "Blitz, Huij & Martens, 'Residual Momentum' (J. Empirical Finance 2011) https://doi.org/10.1016/j.jempfin.2011.01.003"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'risky': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB']}
    overlays = ['market_trend']
