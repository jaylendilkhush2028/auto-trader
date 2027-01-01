"""Backlog idea #378159 (cycle_state_momentum). Generated from research/backlog.jsonl.

Split the market into bull / correction / bear / rebound states from a slow and a fast trend signal, and pick how much stock to hold in each state (fixed in-between amounts, or learned from past data) | slight adjustment: + crash vol exit.
Why it might work: plain trend rules lose most at turning points (late out at tops, late back in after crashes); treating corrections and rebounds as their own states cut that loss and raised Sharpe out of sample.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 378159
    family = "cycle_state_momentum"
    description = "Split the market into bull / correction / bear / rebound states from a slow and a fast trend signal, and pick how much stock to hold in each state (fixed in-between amounts, or learned from past data) | slight adjustment: + crash vol exit."
    source = "Goulding, Harvey & Mazzoleni, 'Momentum turning points' (Journal of Financial Economics 149(3), 2023); Garg, Goulding, Harvey & Mazzoleni, 'Breaking bad trends' (Financial Analysts Journal 2021) https://econpapers.repec.org/RePEc:eee:jfinec:v:149:y:2023:i:3:p:378-406"
    symbols = ["SPY", "TQQQ"]
    trade_symbols = ["TQQQ"]
    params = {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'slow': 126, 'fast': 21, 'mode': 'learned', 'correction': 0.25, 'rebound': 1.0, 'bear': 0.0, 'window': 756, 'min_obs': 40, 'freq': 'D'}
    overlays = ['crash_vol']
