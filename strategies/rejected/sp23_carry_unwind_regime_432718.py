"""Backlog idea #434472 (carry_unwind_regime). Generated from research/backlog.jsonl.

Watch the currencies traders borrow (yen FXY, Swiss franc FXF) against the ones they buy (Australian, Canadian, British, euro or the US dollar). When the borrowed currency jumps unusually hard over 3 to 63 days, wait in Treasuries, gold, staples, utilities, yen or cash until the jump fades; otherwise hold stocks, tech, small caps, foreign or 2x/3x ETFs | sprint 23 new category: funding=FXY, target=none, n=15, vol_n=126, enter=2.0, exit=0.25, risk_on=QLD, risk_off=GLD, trend=200, freq=D.
Why it might work: carry traders borrow cheap yen and francs to buy riskier assets; when losses or tighter funding force them out they must buy those currencies back and sell risky assets together, so a sharp yen or franc jump shows forced selling that can spread to stocks; Brunnermeier, Nagel and Pedersen document these crashes and their link to falling risk appetite and funding liquidity.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 434472
    family = "carry_unwind_regime"
    description = "Watch the currencies traders borrow (yen FXY, Swiss franc FXF) against the ones they buy (Australian, Canadian, British, euro or the US dollar). When the borrowed currency jumps unusually hard over 3 to 63 days, wait in Treasuries, gold, staples, utilities, yen or cash until the jump fades; otherwise hold stocks, tech, small caps, foreign or 2x/3x ETFs | sprint 23 new category: funding=FXY, target=none, n=15, vol_n=126, enter=2.0, exit=0.25, risk_on=QLD, risk_off=GLD, trend=200, freq=D."
    source = "Brunnermeier, Nagel & Pedersen, 'Carry Trades and Currency Crashes' (NBER Macroeconomics Annual 2008) https://www.nber.org/papers/w14473"
    symbols = ["FXY", "QLD", "GLD"]
    trade_symbols = ["QLD", "GLD"]
    params = {'funding': 'FXY', 'target': 'none', 'n': 15, 'vol_n': 126, 'enter': 2.0, 'exit': 0.25, 'risk_on': 'QLD', 'risk_off': 'GLD', 'trend': 200, 'freq': 'D'}
    overlays = []
