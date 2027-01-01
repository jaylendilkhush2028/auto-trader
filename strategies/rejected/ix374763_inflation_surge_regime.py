"""Backlog idea #374763 (inflation_surge_regime). Generated from research/backlog.jsonl.

Watch how fast inflation expectations rise (TIPS vs Treasuries breakeven, commodity prices, or both): hold US stocks while inflation is calm and rotate to commodities, energy, materials, gold, TIPS, short bonds or cash while it is surging | slight adjustment: thr 0.01 -> 0.006; + market trend exit.
Why it might work: rising inflation pushes up discount rates and squeezes margins, so stocks and nominal bonds do badly in inflation surges while real assets do well; across 8 US inflation regimes since 1926 equities averaged about -7% real a year and commodities about +20%, and market-implied breakevens catch these regimes early.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374763
    family = "inflation_surge_regime"
    description = "Watch how fast inflation expectations rise (TIPS vs Treasuries breakeven, commodity prices, or both): hold US stocks while inflation is calm and rotate to commodities, energy, materials, gold, TIPS, short bonds or cash while it is surging | slight adjustment: thr 0.01 -> 0.006; + market trend exit."
    source = "Neville, Draaisma, Funnell, Harvey & Van Hemert, 'The Best Strategies for Inflationary Times' (SSRN 2021); Fama & Schwert, 'Asset Returns and Inflation' (JFE 1977) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3813202"
    symbols = ["TIP", "IEF", "DBC", "QLD", "SHY"]
    trade_symbols = ["QLD", "SHY"]
    params = {'gauge': 'both', 'growth': 'QLD', 'hedge': 'SHY', 'n': 42, 'signal': 'ret', 'thr': 0.006, 'lookback': 252, 'trend': 200, 'freq': 'W'}
    overlays = ['market_trend']
