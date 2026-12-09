"""Backlog idea #13092 (macro_announcement). Generated from research/backlog.jsonl.

[48 News-based] Hold only over scheduled employment-report and FOMC days. On QQQ (daily), settings {'pre': 1}.
Why it might work: investors demand a premium for holding stocks over scheduled macro announcements, when risk is resolved.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 13092
    family = "macro_announcement"
    description = "[48 News-based] Hold only over scheduled employment-report and FOMC days. On QQQ (daily), settings {'pre': 1}."
    source = "Savor & Wilson, 'How Much Do Investors Care About Macroeconomic Risk?' (JFQA 2013) https://ideas.repec.org/a/cup/jfinqa/v48y2013i02p343-375_00.html"
    symbols = ["QQQ"]
    trade_symbols = []
    params = {'pre': 1}
    overlays = []
