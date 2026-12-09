"""Backlog idea #13322 (intraday_pa_liquidity_sweep, 15m bars). Generated from research/backlog.jsonl.

[9 Liquidity sweep / 25 Liquidity grab] Trade below the n-bar low then close back above it; exit on a close above the prior bar's high (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True}.
Why it might work: large players need liquidity: sweeps of obvious highs/lows and fast one-sided moves can show where they are positioned.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 13322
    rule = 'pa_liquidity_sweep'
    symbols = ['SPY']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "[9 Liquidity sweep / 25 Liquidity grab] Trade below the n-bar low then close back above it; exit on a close above the prior bar's high (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True}."
    source = "Osler, 'Currency Orders and Exchange Rate Dynamics: An Explanation for the Predictive Success of Technical Analysis' (J. Finance 2003): stop-loss cascades through round levels https://doi.org/10.1111/1540-6261.00594"
