"""Backlog idea #1775 (xs_low_max). Generated from research/backlog.jsonl.

Hold the 3 ETFs with the smallest biggest-one-day-gain over the last month (avoid lottery-like ETFs), monthly on the 9 SPDR sectors.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1775
    family = "xs_low_max"
    description = "Hold the 3 ETFs with the smallest biggest-one-day-gain over the last month (avoid lottery-like ETFs), monthly on the 9 SPDR sectors."
    source = "Bali, Cakici & Whitelaw, 'Maxing Out: Stocks as Lotteries and the Cross-Section of Expected Returns' (JFE 2011) https://econpapers.repec.org/RePEc:eee:jfinec:v:99:y:2011:i:2:p:427-446"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {'top_k': 3}
    overlays = []
