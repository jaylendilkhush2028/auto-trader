"""Backlog idea #13319 (intraday_pa_structure_block, 15m bars). Generated from research/backlog.jsonl.

[26 Breaker / 27 Mitigation / 22 Unicorn] Block from the swing before a structure break: breaker if that swing swept the prior one, mitigation if it failed; buy the return (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True}.
Why it might work: large players need liquidity: sweeps of obvious highs/lows and fast one-sided moves can show where they are positioned.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 13319
    rule = 'pa_structure_block'
    symbols = ['QQQ']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "[26 Breaker / 27 Mitigation / 22 Unicorn] Block from the swing before a structure break: breaker if that swing swept the prior one, mitigation if it failed; buy the return (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True}."
    source = "ICT (Michael Huddleston) mentorship concepts, mechanical definitions after LuxAlgo's concept library https://www.luxalgo.com/library/concept/mitigation-block/"
