"""Backlog idea #175681 (blend). Generated from research/backlog.jsonl.

Follow the US dollar (UUP): hold emerging markets, foreign stocks, gold, commodities, small caps or US stocks while the dollar is flat or falling, and wait in US stocks, bonds or cash while it climbs hard (by its recent return, its distance from its average, or how unusual the rise is) | sprint 14 new category: dollar=UUP, risk_on=SMH, risk_off=IEF, n=252, signal=pct, thr=0.1, ma=150, lookback=504, scale=False, trend=0, freq=D | mutation: blend with mix83547_ibs_re_lead_l (equal weight).
Why it might work: most cross-border borrowing is in dollars, so a rising dollar tightens credit around the world and drains risk appetite (the 'global dollar' channel), while the dollar factor carries a risk premium that pays off in bad times; dollar swings have been a strong lead on emerging-market and commodity returns.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 175681
    family = "blend"
    description = "Follow the US dollar (UUP): hold emerging markets, foreign stocks, gold, commodities, small caps or US stocks while the dollar is flat or falling, and wait in US stocks, bonds or cash while it climbs hard (by its recent return, its distance from its average, or how unusual the rise is) | sprint 14 new category: dollar=UUP, risk_on=SMH, risk_off=IEF, n=252, signal=pct, thr=0.1, ma=150, lookback=504, scale=False, trend=0, freq=D | mutation: blend with mix83547_ibs_re_lead_l (equal weight)."
    source = "Bruno & Shin, 'Cross-Border Banking and Global Liquidity' (Review of Economic Studies 2015); Avdjiev, Du, Koch & Shin, 'The Dollar, Bank Leverage, and Deviations from Covered Interest Parity' (AER: Insights 2019); Lustig, Roussanov & Verdelhan, 'Countercyclical Currency Risk Premia' (JFE 2014) https://doi.org/10.1093/restud/rdu042"
    symbols = ["UUP", "SMH", "IEF", "QLD", "HYG", "QQQ", "SPY", "TQQQ"]
    trade_symbols = ["SMH", "IEF", "QLD", "TQQQ"]
    params = {'parts': [{'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'SMH', 'IEF'], 'params': {'dollar': 'UUP', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 252, 'signal': 'pct', 'thr': 0.1, 'ma': 150, 'lookback': 504, 'scale': False, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
