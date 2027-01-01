"""Backlog idea #374788 (inflation_surge_regime). Generated from research/backlog.jsonl.

Watch how fast inflation expectations rise (TIPS vs Treasuries breakeven, commodity prices, or both): hold US stocks while inflation is calm and rotate to commodities, energy, materials, gold, TIPS, short bonds or cash while it is surging | slight adjustment: freq D -> M.
Why it might work: rising inflation pushes up discount rates and squeezes margins, so stocks and nominal bonds do badly in inflation surges while real assets do well; across 8 US inflation regimes since 1926 equities averaged about -7% real a year and commodities about +20%, and market-implied breakevens catch these regimes early.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374788
    family = "inflation_surge_regime"
    description = "Watch how fast inflation expectations rise (TIPS vs Treasuries breakeven, commodity prices, or both): hold US stocks while inflation is calm and rotate to commodities, energy, materials, gold, TIPS, short bonds or cash while it is surging | slight adjustment: freq D -> M."
    source = "Neville, Draaisma, Funnell, Harvey & Van Hemert, 'The Best Strategies for Inflationary Times' (SSRN 2021); Fama & Schwert, 'Asset Returns and Inflation' (JFE 1977) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3813202"
    symbols = ["TIP", "IEF", "DBC", "QLD", "XLB"]
    trade_symbols = ["QLD", "XLB"]
    params = {'gauge': 'both', 'growth': 'QLD', 'hedge': 'XLB', 'n': 252, 'signal': 'ret', 'thr': 0.04, 'lookback': 504, 'trend': 0, 'freq': 'M'}
    overlays = []
