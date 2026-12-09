"""Backlog idea #15855 (ma_rule). Generated from research/backlog.jsonl.

[101-120 Moving averages] Trend, golden/death cross, triple, ribbon, envelope, pullback, bounce, reversal, slope and multi-timeframe rules on SMA/EMA/WMA/Hull/DEMA/TEMA/ZLEMA/KAMA. On QQQ (daily), settings {'kind': 'sma', 'mode': 'cross', 'fast': 50, 'slow': 200}.
Why it might work: investors under-react and then herd, so indicator readings of trend or exhaustion persist for a while.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 15855
    family = "ma_rule"
    description = "[101-120 Moving averages] Trend, golden/death cross, triple, ribbon, envelope, pullback, bounce, reversal, slope and multi-timeframe rules on SMA/EMA/WMA/Hull/DEMA/TEMA/ZLEMA/KAMA. On QQQ (daily), settings {'kind': 'sma', 'mode': 'cross', 'fast': 50, 'slow': 200}."
    source = "Brock, Lakonishok & LeBaron (J. Finance 1992); Kaufman, 'Trading Systems and Methods' (KAMA); Hull (2005) HMA; Colby, 'The Encyclopedia of Technical Market Indicators' (2nd ed. 2003) https://doi.org/10.1111/j.1540-6261.1992.tb04681.x"
    symbols = ["QQQ"]
    trade_symbols = []
    params = {'kind': 'sma', 'mode': 'cross', 'fast': 50, 'slow': 200}
    overlays = []
