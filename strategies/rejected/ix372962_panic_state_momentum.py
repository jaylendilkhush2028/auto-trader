"""Backlog idea #372962 (panic_state_momentum). Generated from research/backlog.jsonl.

Hold the strongest sectors (or the strongest of stocks, small caps, foreign, emerging, bonds, gold and commodities), except in a 'panic state': the market (SPY, QQQ or IWM) is down over the last 6 months to 2 years while its volatility is high. Then hold the index, buy the biggest losers, or wait in Treasuries, gold, staples or cash | slight adjustment: rev_n 504 -> 302.
Why it might work: momentum's big crashes (1932, 2009) all came in panic states: after a bear market with high volatility, the beaten-down losers carry the most market risk and rebound hardest when the market turns, so the winners lag badly; the state is known in advance and avoiding it roughly doubles momentum's Sharpe ratio in the paper, across US stocks, countries and asset classes.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372962
    family = "panic_state_momentum"
    description = "Hold the strongest sectors (or the strongest of stocks, small caps, foreign, emerging, bonds, gold and commodities), except in a 'panic state': the market (SPY, QQQ or IWM) is down over the last 6 months to 2 years while its volatility is high. Then hold the index, buy the biggest losers, or wait in Treasuries, gold, staples or cash | slight adjustment: rev_n 504 -> 302."
    source = "Daniel & Moskowitz, 'Momentum Crashes' (JFE 2016); Barroso & Santa-Clara, 'Momentum Has Its Moments' (JFE 2015) https://doi.org/10.1016/j.jfineco.2015.12.002"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "GLD", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "GLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'market': 'QQQ', 'safe': 'GLD', 'bear_n': 252, 'bear_thr': -0.05, 'vol_n': 21, 'vol_q': 0.5, 'lookback': 1260, 'mom_n': 252, 'skip': 0, 'top_k': 1, 'panic_mode': 'off', 'rev_n': 302, 'freq': 'W'}
    overlays = []
