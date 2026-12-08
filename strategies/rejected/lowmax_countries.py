"""Backlog idea #1790 (xs_low_max). Generated from research/backlog.jsonl.

Hold the 3 ETFs with the smallest biggest-one-day-gain over the last month (avoid lottery-like ETFs), monthly on 18 country ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1790
    family = "xs_low_max"
    description = "Hold the 3 ETFs with the smallest biggest-one-day-gain over the last month (avoid lottery-like ETFs), monthly on 18 country ETFs."
    source = "Bali, Cakici & Whitelaw, 'Maxing Out: Stocks as Lotteries and the Cross-Section of Expected Returns' (JFE 2011) https://econpapers.repec.org/RePEc:eee:jfinec:v:99:y:2011:i:2:p:427-446"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    trade_symbols = []
    params = {'top_k': 3}
    overlays = []
