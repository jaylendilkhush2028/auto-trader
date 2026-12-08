"""Backlog idea #1798 (xs_low_max). Generated from research/backlog.jsonl.

Hold the 3 lowest-MAX ETFs (smallest best day last month) among those above their 200-day, monthly on the 9 SPDR sectors.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1798
    family = "xs_low_max"
    description = "Hold the 3 lowest-MAX ETFs (smallest best day last month) among those above their 200-day, monthly on the 9 SPDR sectors."
    source = "Bali, Cakici & Whitelaw, 'Maxing Out: Stocks as Lotteries and the Cross-Section of Expected Returns' (JFE 2011) https://econpapers.repec.org/RePEc:eee:jfinec:v:99:y:2011:i:2:p:427-446"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {'trend': 200}
    overlays = []
