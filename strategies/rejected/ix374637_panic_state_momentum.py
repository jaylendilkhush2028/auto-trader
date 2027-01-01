"""Backlog idea #374637 (panic_state_momentum). Generated from research/backlog.jsonl.

Hold the strongest sectors (or the strongest of stocks, small caps, foreign, emerging, bonds, gold and commodities), except in a 'panic state': the market (SPY, QQQ or IWM) is down over the last 6 months to 2 years while its volatility is high. Then hold the index, buy the biggest losers, or wait in Treasuries, gold, staples or cash | slight adjustment: mom_n 126 -> 158.
Why it might work: momentum's big crashes (1932, 2009) all came in panic states: after a bear market with high volatility, the beaten-down losers carry the most market risk and rebound hardest when the market turns, so the winners lag badly; the state is known in advance and avoiding it roughly doubles momentum's Sharpe ratio in the paper, across US stocks, countries and asset classes.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374637
    family = "panic_state_momentum"
    description = "Hold the strongest sectors (or the strongest of stocks, small caps, foreign, emerging, bonds, gold and commodities), except in a 'panic state': the market (SPY, QQQ or IWM) is down over the last 6 months to 2 years while its volatility is high. Then hold the index, buy the biggest losers, or wait in Treasuries, gold, staples or cash | slight adjustment: mom_n 126 -> 158."
    source = "Daniel & Moskowitz, 'Momentum Crashes' (JFE 2016); Barroso & Santa-Clara, 'Momentum Has Its Moments' (JFE 2015) https://doi.org/10.1016/j.jfineco.2015.12.002"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "TLT", "IEF", "GLD", "DBC"]
    trade_symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "TLT", "IEF", "GLD", "DBC"]
    params = {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'TLT', 'IEF', 'GLD', 'DBC'], 'market': 'IWM', 'safe': 'SHY', 'bear_n': 252, 'bear_thr': -0.05, 'vol_n': 63, 'vol_q': 0.7, 'lookback': 1260, 'mom_n': 158, 'skip': 0, 'top_k': 4, 'panic_mode': 'reversal', 'rev_n': 126, 'freq': 'M'}
    overlays = ['vol_target']
