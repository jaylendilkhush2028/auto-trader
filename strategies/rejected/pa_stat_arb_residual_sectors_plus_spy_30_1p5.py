"""Backlog idea #13050 (stat_arb_residual). Generated from research/backlog.jsonl.

[32 Statistical arbitrage] Avellaneda-Lee s-score of each ETF's market-residual; buy s < -1.25 hedged with beta x SPY. On XLK, XLF, XLE, XLV, XLY, XLP, XLI, XLU, XLB, QQQ, SMH, SPY (daily), settings {'market': 'SPY', 'n': 30, 'entry': 1.5}.
Why it might work: prices of closely related assets, or a price and its own average, are pulled back together by arbitrage capital.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 13050
    family = "stat_arb_residual"
    description = "[32 Statistical arbitrage] Avellaneda-Lee s-score of each ETF's market-residual; buy s < -1.25 hedged with beta x SPY. On XLK, XLF, XLE, XLV, XLY, XLP, XLI, XLU, XLB, QQQ, SMH, SPY (daily), settings {'market': 'SPY', 'n': 30, 'entry': 1.5}."
    source = "Avellaneda & Lee, 'Statistical arbitrage in the US equities market' (Quantitative Finance 2010) https://doi.org/10.1080/14697680903124632"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SMH", "SPY"]
    trade_symbols = []
    params = {'market': 'SPY', 'n': 30, 'entry': 1.5}
    overlays = []
