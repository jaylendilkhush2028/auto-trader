"""Backlog idea #42526 (intraday_pa_ma_rule, 1h bars). Generated from research/backlog.jsonl.

[101-120 Moving averages] Trend, golden/death cross, triple, ribbon, envelope, pullback, bounce, reversal, slope and multi-timeframe rules on SMA/EMA/WMA/Hull/DEMA/TEMA/ZLEMA/KAMA (intraday bars, flat at the close) QQQ on 1h bars, settings {'kind': 'ema', 'mode': 'pullback', 'fast': 20, 'slow': 50, 'side': 'both'} | sprint 3 (trend_following) variation: fast 20 -> 40; slow 50 -> 25.
Why it might work: investors under-react and then herd, so indicator readings of trend or exhaustion persist for a while.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 42526
    rule = 'pa_ma_rule'
    symbols = ['QQQ']
    timeframe = '1h'
    flat_overnight = True
    params = {'kind': 'ema', 'mode': 'pullback', 'fast': 40, 'slow': 25, 'side': 'both'}
    description = "[101-120 Moving averages] Trend, golden/death cross, triple, ribbon, envelope, pullback, bounce, reversal, slope and multi-timeframe rules on SMA/EMA/WMA/Hull/DEMA/TEMA/ZLEMA/KAMA (intraday bars, flat at the close) QQQ on 1h bars, settings {'kind': 'ema', 'mode': 'pullback', 'fast': 20, 'slow': 50, 'side': 'both'} | sprint 3 (trend_following) variation: fast 20 -> 40; slow 50 -> 25."
    source = "Brock, Lakonishok & LeBaron (J. Finance 1992); Kaufman, 'Trading Systems and Methods' (KAMA); Hull (2005) HMA; Colby, 'The Encyclopedia of Technical Market Indicators' (2nd ed. 2003) https://doi.org/10.1111/j.1540-6261.1992.tb04681.x"
