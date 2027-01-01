"""Backlog idea #376473 (dollar_cycle_regime). Generated from research/backlog.jsonl.

Follow the US dollar (UUP): hold emerging markets, foreign stocks, gold, commodities, small caps or US stocks while the dollar is flat or falling, and wait in US stocks, bonds or cash while it climbs hard (by its recent return, its distance from its average, or how unusual the rise is) | slight adjustment: lookback 504 -> 302.
Why it might work: most cross-border borrowing is in dollars, so a rising dollar tightens credit around the world and drains risk appetite (the 'global dollar' channel), while the dollar factor carries a risk premium that pays off in bad times; dollar swings have been a strong lead on emerging-market and commodity returns.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 376473
    family = "dollar_cycle_regime"
    description = "Follow the US dollar (UUP): hold emerging markets, foreign stocks, gold, commodities, small caps or US stocks while the dollar is flat or falling, and wait in US stocks, bonds or cash while it climbs hard (by its recent return, its distance from its average, or how unusual the rise is) | slight adjustment: lookback 504 -> 302."
    source = "Bruno & Shin, 'Cross-Border Banking and Global Liquidity' (Review of Economic Studies 2015); Avdjiev, Du, Koch & Shin, 'The Dollar, Bank Leverage, and Deviations from Covered Interest Parity' (AER: Insights 2019); Lustig, Roussanov & Verdelhan, 'Countercyclical Currency Risk Premia' (JFE 2014) https://doi.org/10.1093/restud/rdu042"
    symbols = ["UUP", "UPRO", "SPY"]
    trade_symbols = ["UPRO", "SPY"]
    params = {'dollar': 'UUP', 'risk_on': 'UPRO', 'risk_off': 'SPY', 'n': 189, 'signal': 'ret', 'thr': 0.02, 'ma': 50, 'lookback': 302, 'scale': False, 'trend': 0, 'freq': 'W'}
    overlays = []
